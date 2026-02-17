from pymongo import MongoClient
from dataclasses import dataclass
from typing import Optional, Union
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URL"))
db = client[os.getenv("DB_NAME")]
users = db[os.getenv("COLLECTION_NAME")]

@dataclass
class User:
    username: str
    password: Union[str, bytes]
    email: str

    def to_dict(self):
        return {
            "username": self.username,
            "password": self.password,
            "email": self.email,
        }

def create_user(username: str, password: Union[str, bytes], email: str):
    user = User(username=username, password=password, email=email)
    return users.insert_one(user.to_dict())

def find_user_by_username(username: str) -> Optional[dict]:
    return users.find_one({"username": username})

def find_user_by_email(email: str) -> Optional[dict]:
    return users.find_one({"email": email})