import os

import json
from db.connection import get_connection
from utils.passwords import hash_password
from dotenv import load_dotenv
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

env = os.getenv("ENV", "development")
load_dotenv(f".env.{env}")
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
        address VARCHAR(255) NOT NULL,
        lat FLOAT(8),
        long FLOAT(8),
        is_public BOOLEAN NOT NULL,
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
        date_added TIMESTAMPTZ DEFAULT NOW(),
        CONSTRAINT unique_user_record UNIQUE (user_id, record_id)
    );"""
    )

    cursor.close()

def drop_tables_if_they_exist(connection):
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS users_record_collections")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.close()

def seed_data(file_path, connection):
    cursor= connection.cursor()
    with open (file_path) as file:
        data = json.load(file)
        cursor.close()
        return data

def seed_user_data(connection):
    users_data = seed_data(f"db/data/{test_data_prefix}users.json", connection)
    cursor= connection.cursor()
    geolocator = Nominatim(user_agent=os.getenv("GEOPYUSERAGENT"), timeout=20)
    geocode = RateLimiter(geolocator.geocode,
                          min_delay_seconds=1, # if still failing, extend min delay
                          swallow_exceptions=False)
    test_coords_tracker = 0
    if env == 'test':
        users = []
        for x in range(100):
            users.append((
                f'test_user_{x}@email.com',
                hash_password('pwd'),
                f'test_user_{x}',
                f'name{x}',
                f'no. {x}, Testing House, Test Street, Test Town',
                51.4779+test_coords_tracker,
                -0.0015+test_coords_tracker,
                True
            ))
            test_coords_tracker += 1 # set coords manually for test data, to avoid reliance on external resource

        statement = "INSERT INTO users (email, password, username, name, address, lat, long, is_public) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);"
        cursor.executemany(statement, users)
    else:
        for user in users_data:
            location = None
            coords = None
            try:
                location = geocode(user["address"])
                coords = {'latitude':location.latitude,'longitude':location.longitude}
            except AttributeError:
                try:
                    location = geocode(''.join(user["address"].split(',')[1:]))
                    coords = {'latitude':location.latitude,'longitude':location.longitude}
                except:
                    continue
            statement = "INSERT INTO users (email, password, username, name, address, lat, long, is_public) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);"
            cursor.execute(statement, (user['email'], hash_password(user['password']), user['username'], user['name'], user['address'], coords['latitude'], coords['longitude'], user['is_public']))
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



if __name__== '__main__':
    connection = get_connection()
    seed(connection)
    connection.close()