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
    
    # 删除 auth 相关的迁移记录
    cur.execute("DELETE FROM django_migrations WHERE app = 'auth';")
    print("已清理 auth 迁移记录")
    
    conn.commit()
    cur.close()
    conn.close()
    
    print("✅ 修复完成，现在可以运行 python manage.py migrate auth")
    
except Exception as e:
    print(f"❌ 修复失败: {e}")