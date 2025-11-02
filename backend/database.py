from pymongo import MongoClient
import os

client = MongoClient("mongodb://localhost:27017/")
db = client["voice_crud"]
collection = db["users"]
