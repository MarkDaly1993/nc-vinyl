from connection import get_connection

def connection_test():
    if get_connection():
        print("Connected successfully!")
        get_connection.close()
    else:
        print("Connection failed")