import psycopg2
from connection import get_connection

def create_database_tables(connection):
    cursor = connection.cursor()


    cursor.execute(
    """CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        name VARCHAR(255),
        favourites INT[],
        wishlist INT[]
    );""")

    cursor.execute(
    """CREATE TABLE users_record_collections (
        entry_id SERIAL PRIMARY KEY,
        user_id INT,
        CONSTRAINT fk_users
        FOREIGN KEY (user_id)
        REFERENCES users(id),
        record_id INT,
        date_added TIMESTAMPTZ DEFAULT NOW()
    );"""
    )

    cursor.close()

def drop_tables_if_they_exist(connection):
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS users_record_collections")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.close

def seed_data(file_path, connection):
    cursor= connection.cursor()
    with open (file_path) as file:
        data = json.loads(file)
        cursor.close()
        return data

def 



    

def seed(connection):
    drop_tables_if_they_exist(connection)
    create_database_tables(connection)
    connection.commit()



#if __name__== '__main__':
connection = get_connection()
seed(connection)
connection.close()