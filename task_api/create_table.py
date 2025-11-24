from db import connect_db

conn = connect_db()
cursor = conn.cursor()

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'user_details')
BEGIN
    CREATE TABLE user_details (
        user_id INT IDENTITY PRIMARY KEY,
        name VARCHAR(50),
        email VARCHAR(100)
    );
END
""")

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'tasks')
BEGIN
    CREATE TABLE tasks (
        task_id INT IDENTITY PRIMARY KEY,
        title VARCHAR(50),
        description VARCHAR(60),
        status VARCHAR(50),
        due_date DATE
    );
END
""")

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'task_assignee')
BEGIN
    CREATE TABLE task_assignee (
        id INT IDENTITY PRIMARY KEY,
        task_id INT,
        user_name VARCHAR(30)
    );
END
""")

conn.commit()
conn.close()
print("Tables created successfully")
