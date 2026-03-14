import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'clave-super-secreta-pizzeria'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:ROOT@127.0.0.1/examepizza'
    SQLALCHEMY_TRACK_MODIFICATIONS = False