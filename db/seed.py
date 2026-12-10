import psycopg2

def create_database_tables(connection):
    cursor = connection.cursor()


    cursor.execute(
        """CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        name? VARCHAR(255),
        favourites? VARCHAR(255)[],
        wishlist? VARCHAR(255)[]
        );""")

    cursor.execute(
        """CREATE TABLE users_record_collections (
        entry_id SERIAL PRIMARY KEY,
        user_id INT,
        CONSTRAINT fk_users
        FOREIGN KEY (user_id)
        REFERENCES user(id),
        record_id INT,
        date_added TIMESTAMPZ DEFAULT NOW()
        );"""
    )

    cursor.close()

def drop_tables_if_they_exist(connection):
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS users_record_collections")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.close

def seed(connection):
    drop_tables_if_they_exist(connection)
    create_database_tables(connection)
    connection.commit()


if __name__== '__main__':
    seed(connection)