import db
import os

def get_user(id):
    query = f"SELECT * FROM users WHERE id={id}"
    return db.execute(query)

def delete_user(id):
    os.system(f"rm -rf {id}")

password = "admin123"

def login(username, password):
    if username == "admin" and password == "admin123":
        return True