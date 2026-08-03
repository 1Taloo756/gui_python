import sqlite3

connection = sqlite3.connect("school.db")

cursor = connection.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT,age  INTEGER,grade TEXT)"""
)

cursor.execute("INSERT INTO students(name,age,grade)VALUES('Ali',14,'8th')")
cursor.execute("INSERT INTO students(name,age,grade)VALUES('Sara',15,'9th')")
cursor.execute("UPDATE students SET AGE = 21 WHERE ID = 2")
cursor.execute("DELETE FROM students WHERE ID = 1")
connection.commit()
cursor.execute("SELECT*FROM students")
records = cursor.fetchall()

for row in records:
    print(row)

connection.close()
