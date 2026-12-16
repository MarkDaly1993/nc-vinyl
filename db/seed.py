import os

import json
from db.connection import get_connection
from utils.passwords import hash_password

from geopy.geocoders import Nominatim

env = os.getenv("ENV", "development")

test_data_prefix = "test_" if env == "test" else ""


def create_database_tables(connection):
    cursor = connection.cursor()


    cursor.execute(
    """CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        name VARCHAR(255),
        address VARCHAR(255) NOT NULL,
        lat FLOAT(8),
        long FLOAT(8),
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
    geolocator = Nominatim(user_agent="nc-vinyl")
    test_coords_tracker = 0
    if os.getenv('ENV') == 'test':
        for x in range(100):
            user = {
                'email':f'test_user_{x}@email.com',
                'password':'pwd',
                'name':f'name{x}',
                'address':f'no. {x}, Testing House, Test Street, Test Town',
                'latitude':51.4779+test_coords_tracker,
                'longitude':-0.0015+test_coords_tracker
            }
            statement = "INSERT INTO users (email, password, name, address, lat, long) VALUES (%s, %s, %s, %s, %s, %s);"
            cursor.execute(statement, (user['email'], user['password'], user['name'], user['address'], user['latitude'], user['longitude']))
            test_coords_tracker += 1 # set coords manually for test data, to avoid reliance on external resource
    else:
        for user in users_data:
            location = geolocator.geocode(user["address"])
            coords = {'latitude':location.latitude,'longitude':location.longitude}
            statement = "INSERT INTO users (email, password, name, address, lat, long) VALUES (%s, %s, %s, %s, %s, %s);"
            cursor.execute(statement, (user['email'], user['password'], user['name'], user['address'], coords['latitude'], coords['longitude']))
    for user in users_data:
        statment = "INSERT INTO users (email, password, name) VALUES (%s, %s, %s);"
        cursor.execute(statment, (user['email'], hash_password(user['password']), user['name']))
    cursor.close()

def seed_user_collection(connection):
    collection_data = seed_data(f"db/data/{test_data_prefix}users_record_collections.json", connection)
    cursor= connection.cursor()
    for record in collection_data:
        statement = "INSERT INTO users_record_collections (user_id, record_id) VALUES (%s, %s);"
        cursor.execute(statement, (record['user_id'], record['record_id']))
    cursor.close



    

def seed(connection):
    drop_tables_if_they_exist(connection)
    create_database_tables(connection)
    seed_user_data(connection)
    seed_user_collection(connection)
    connection.commit()



#if __name__== '__main__':
connection = get_connection()
seed(connection)
connection.close()