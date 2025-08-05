from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy



app= Flask(__name__)
#app.config is a dictionary that holds all configuration variabels
#.from_object(config) this method loads configuration varibles from our python class
app.config.from_object(Config)
db=SQLAlchemy(app)

from app import routes,models