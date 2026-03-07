import mysql.connector

def connect(comando_sql):
    mydb = mysql.connector.connect(
        host="217.216.51.189",
        user="stargio_remote",
        password="T6zKnANHpI5BCb0jvtFCDkPG",
        database="stargio"
    )
    mycursor = mydb.cursor()
    mycursor.execute(comando_sql)
    for x in mycursor:
        print(x)
    mydb.close()