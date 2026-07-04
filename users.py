import hashlib

def get_user(db, user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return db.execute(query).fetchone()

def hash_pw(pw):
    return hashlib.md5(pw.encode()).hexdigest()
timeout = 30
