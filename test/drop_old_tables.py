import psycopg2
import os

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
    
    # 删除旧的表（注意：这会丢失数据）
    old_tables = ['users', 'organizations', 'events', 'locations', 'registrations', 'user_bookmarks']
    
    for table in old_tables:
        try:
            cur.execute(f"DROP TABLE IF EXISTS {table} CASCADE;")
            print(f"已删除表: {table}")
        except Exception as e:
            print(f"删除表 {table} 失败: {e}")
    
    conn.commit()
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"❌ 操作失败: {e}")