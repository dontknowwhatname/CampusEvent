import psycopg2
import os

# 设置环境变量
os.environ['PGCLIENTENCODING'] = 'UTF8'

try:
    conn = psycopg2.connect(
        host="10.1.237.243",  # 树莓派IP地址10.0.0.33
        database="campus_events_db",
        user="postgres",
        password="12345",  # 确认树莓派上的密码
        port="5432"
    )
    print("✅ 树莓派数据库连接成功！")
    
    # 测试查询
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()
    print(f"PostgreSQL版本: {version[0]}")
    
    # 检查数据库编码
    cur.execute("SHOW server_encoding;")
    encoding = cur.fetchone()
    print(f"服务器编码: {encoding[0]}")
    
    cur.execute("SHOW client_encoding;")
    client_encoding = cur.fetchone()
    print(f"客户端编码: {client_encoding[0]}")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"❌ 数据库连接失败: {e}")
    print("请检查：")
    print("1. 树莓派PostgreSQL服务是否运行")
    print("2. 防火墙是否允许5432端口")
    print("3. PostgreSQL配置是否允许远程连接")
    print("4. 用户名和密码是否正确")