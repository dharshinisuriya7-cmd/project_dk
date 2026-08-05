from flask import Flask
from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

from extensions import mongo, jwt

def create_app():
    app = Flask(__name__)

    # your existing code...

    return app

app = create_app()   # <-- ADD THIS

if __name__ == "__main__":
    app.run(debug=True, port=5000)