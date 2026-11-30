
from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def home():
    return "Hey bro, Flask app"

@app.route('/insert_data')
def insert_data():
    connection = pymysql.connect(
        host='mysql_container',
        user='root',
        password='demopassword',
        database='demodb'
    )

    try:
        cursor = connection.cursor()

        insert_query = """
            INSERT INTO users (city, temperature)
            VALUES (%s, %s)
        """
        data = ("New York", 25)

        cursor.execute(insert_query, data)
        connection.commit()

        cursor.close()

        return "Data inserted successfully!"

    except Exception as e:
        connection.rollback()
        return f"Database error: {str(e)}"

    finally:
        connection.close()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

# to run the app, use the following command in the terminal:
# docker-compose up -d

# to down the app, use the following command in the terminal:
# docker-compose down

# to restart the app, use the following command in the terminal:
# docker-compose restart

# to rebuild the app, use the following command in the terminal:
# docker-compose up -d --build