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
    
    # 删除所有 Django 相关表
    django_tables = [
        'django_migrations',
        'django_content_type',
        'django_session',
        'django_admin_log',
        'auth_group',
        'auth_group_permissions',
        'auth_permission',
        'auth_user',
        'auth_user_groups',
        'auth_user_user_permissions'
    ]
    
    for table in django_tables:
        try:
            cur.execute(f"DROP TABLE IF EXISTS {table} CASCADE;")
            print(f"已删除表: {table}")
        except Exception as e:
            print(f"删除表 {table} 时出错: {e}")
    
    conn.commit()
    cur.close()
    conn.close()
    
    print("✅ Django 系统表清理完成")
    print("现在可以运行: python manage.py migrate")
    
except Exception as e:
    print(f"❌ 清理失败: {e}")