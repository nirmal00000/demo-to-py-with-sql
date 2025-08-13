import mysql.connector

mydb = mysql.connector.connect(
host = 'localhost',
user='root',
password = 'root',
database ='world')

mycursor =mydb.cursor()
mycursor.execute("show databases")

for i in mycursor:
  print(i)

mycursor.execute("select * from city")
result =mycursor.fetchall()

for i in result:
  print(i)

