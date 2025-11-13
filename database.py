import mysql.connector
from datetime import datetime

# MySQL connection settings
def connect_mysql():
    return mysql.connector.connect(
        host="127.0.0.1",       # Change if needed
        user="root",            # Your MySQL username
        password="root",# Your MySQL password
        database="weather_app"  # Database name created in MySQL
    )

def create_table():
    conn = connect_mysql()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS weather_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            city VARCHAR(100),
            temperature FLOAT,
            humidity INT,
            pressure INT,
            wind_speed FLOAT,
            description VARCHAR(255),
            datetime DATETIME
        )
    """)
    conn.commit()
    conn.close()

def insert_weather(city, temp, humidity, pressure, wind_speed, description):
    conn = connect_mysql()
    c = conn.cursor()
    sql = """
        INSERT INTO weather_history
        (city, temperature, humidity, pressure, wind_speed, description, datetime)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    values = (city, temp, humidity, pressure, wind_speed, description,
              datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    c.execute(sql, values)
    conn.commit()
    conn.close()

def fetch_history(limit=10):
    conn = connect_mysql()
    c = conn.cursor()
    c.execute("""
        SELECT city, temperature, humidity, description, datetime
        FROM weather_history
        ORDER BY id DESC
        LIMIT %s
    """, (limit,))
    
    data = c.fetchall()
    conn.close()
    
    return data
