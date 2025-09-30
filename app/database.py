import json
from pathlib import Path

DB_FILE = Path("users_db.json")

# Inicializar archivo si no existe
if not DB_FILE.exists():
    DB_FILE.write_text(json.dumps({}))

def load_db():
    with DB_FILE.open("r") as f:
        return json.load(f)

def save_db(db):
    with DB_FILE.open("w") as f:
        json.dump(db, f)

def get_user_by_email(email: str):
    db = load_db()
    return db.get(email)

def create_user(nombre: str, email: str, hashed_password: str):
    db = load_db()
    db[email] = {"nombre": nombre, "email": email, "hashed_password": hashed_password}
    save_db(db)
    return db[email]
