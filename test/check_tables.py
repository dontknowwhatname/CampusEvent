import psycopg2
import os

# 设置环境变量
os.environ['PGCLIENTENCODING'] = 'UTF8'

try:
    conn = psycopg2.connect(
        host="10.0.0.33",
        database="campus_events_db",
        user="postgres",
        password="12345",
        port="5432"
    )
    
    cur = conn.cursor()
    
    # 检查所有表
    cur.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """)
    
    tables = cur.fetchall()
    print("数据库中的表：")
    for table in tables:
        print(f"  - {table[0]}")
    
    # 特别检查关键表
    key_tables = ['auth_user', 'django_migrations', 'organizations_organization', 'events_event']
    print("\n关键表检查：")
    for table in key_tables:
        cur.execute(f"SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = '{table}');")
        exists = cur.fetchone()[0]
        status = "✅ 存在" if exists else "❌ 不存在"
        print(f"  {table}: {status}")
    
    # 检查django_migrations表的内容
    cur.execute("SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = 'django_migrations');")
    if cur.fetchone()[0]:
        print("\ndjango_migrations表中的记录：")
        cur.execute("SELECT app, name FROM django_migrations ORDER BY app, name;")
        migrations = cur.fetchall()
        for migration in migrations:
            print(f"  - {migration[0]}.{migration[1]}")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"❌ 检查失败: {e}")