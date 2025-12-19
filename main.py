import sqlite3
import pandas as pd

df = pd.read_csv("students.csv")
print(df)




conn = sqlite3.connect(":memory:")

#conecting df(database) with SQL
df.to_sql("students",conn,index=False,if_exists="replace")

#Function 01: SELECT
#print(pd.read_sql("SELECT * FROM students",conn))
#Function 2: Selection specific columns

pd.read_sql("SELECT name,marks FROM students",conn)

#Function 3: WHERE -> FILTERING rows

pd.read_sql("SELECT * FROM students WHERE marks>80",conn)

#Function 4: WHERE with AND

pd.read_sql("SELECT * FROM students WHERE city == 'Pune' AND marks>80",conn)


#Function 5: ORDER BY -> USED TO SORT DATA

pd.read_sql("SELECT * FROM students ORDER BY marks DESC",conn)

#unction 6: LIMIT -> RESTRICTS OUTPUT ROWS
pd.read_sql("SELECT*FROM students ORDER BY marks DESC LIMIT 3",conn)

#Function 7: COUNT()

pd.read_sql("SELECT COUNT(*) AS total_students FROM students",conn)

#Function 8: AVG
pd.read_sql("SELECT AVG(marks) AS average_marks FROM students",conn)

#Function 9:MAX() and MIN()
pd.read_sql("SELECT MAX(marks) as highest , MIN(marks) as lowest FROM students",conn)

#Function 10: GROUP BY
#print(pd.read_sql("SELECT city, AVG(marks) as avg_marks FROM stuents GROUP BY city",conn))

#function 11: HAVING

print(pd.read_sql("""SELECT city , AVG(marks) AS avg_marks
FROM  students
GROUP BY city
HAVING AVG(marks) > 80
""",conn))

#Function 12: DISTINCT

pd.read_sql("SELECT DISTINCT city FROM students",conn)

#print(pd.read_sql("SELECT DISTINCT city FROM students",conn))

