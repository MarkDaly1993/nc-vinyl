import os

import json
from db.connection import get_connection
from utils.passwords import hash_password

env = os.getenv("ENV", "development")

test_data_prefix = "test_" if env == "test" else ""


def create_database_tables(connection):
    cursor = connection.cursor()


    cursor.execute(
    """CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        username VARCHAR(255) UNIQUE NOT NULL,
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
        data = json.load(file)
        cursor.close()
        return data

def seed_user_data(connection):
    users_data = seed_data(f"db/data/{test_data_prefix}users.json", connection)
    cursor= connection.cursor()
    for user in users_data:
        statement = "INSERT INTO users (email, username, password, name) VALUES (%s, %s, %s, %s);"
        cursor.execute(statement, (user['email'], user['username'], hash_password(user['password']), user['name']))
    cursor.close()

def seed_user_collection(connection):
    collection_data = seed_data(f"db/data/{test_data_prefix}users_record_collections.json", connection)
    cursor= connection.cursor()
    for record in collection_data:
        statment = "INSERT INTO users_record_collections (user_id, record_id) VALUES (%s, %s);"
        cursor.execute(statment, (record['user_id'], record['record_id']))
    cursor.close



    

def seed(connection):
    drop_tables_if_they_exist(connection)
    create_database_tables(connection)
    seed_user_data(connection)
    seed_user_collection(connection)
    connection.commit()



if __name__== '__main__':
    connection = get_connection()
    seed(connection)
    connection.close()