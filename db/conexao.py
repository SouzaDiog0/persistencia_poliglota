import sqlite3
from pymongo import MongoClient

def conectar_sqlite():
    return sqlite3.connect("geoapp.db")

def conectar_mongo():
    client = MongoClient("mongodb://localhost:27017/")
    return client['geoapp']
