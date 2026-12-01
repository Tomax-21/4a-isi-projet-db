"""Usage : python createAdmin.py <username> <password>"""
import argparse

import bcrypt
from sqlmodel import Session, create_engine

from app.db.models import User, UserRole   # à adapter

from app.db import database

def hash_password(password):
    password_bytes = password.encode()
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode()


parser = argparse.ArgumentParser(description="Créer un administrateur.")
parser.add_argument("username")
parser.add_argument("password")
args = parser.parse_args()

with Session(create_engine(database.DATABASE_URL)) as session:
    session.add(User(
        username=args.username,
        password_hash=hash_password(args.password),
        role=UserRole.ADMIN,
        must_change_password=False,
    ))
    session.commit()

print(f"Administrateur « {args.username} » créé.")