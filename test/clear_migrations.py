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
    
    # 删除自定义应用的迁移记录
    cur.execute("DELETE FROM django_migrations WHERE app IN ('organizations', 'events', 'users');")
    
    print("已清理自定义应用的迁移记录")
    
    conn.commit()
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"❌ 清理失败: {e}")