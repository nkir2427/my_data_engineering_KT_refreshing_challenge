from flask import Flask
import pymysql            # library in python to connect with mysql for sql works
app =Flask(__name__)

#def db_connection():

@app.route('/')
def home():
    return "Hello,Flask !"
@app.route('/insert_data')
def insert_data():
    #connect to the database
    connection = pymysql.connect(
        host='mysql_container',
        user='root',
        passwd='demopassword',
        database='moviesdb'
    )    

    #create a cursor object
    cursor = connection.cursor()

    #Insert data into the table

    insert_query = "INSERT INTO users (city, temperature) VALUES (%s, %s)"
    data = ('New York', 25)
    cursor.execute(insert_query, data)
    connection.commit()

    #close the cursor and connection
    cursor.close()
    connection.close()

    #simulate data insertion logic
    return "Data inserted successfully"


if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)
