from flask import current_app as app
from app import db


def init_app(app):
   @app.route('/')
   @app.route('/user')
   def user():
      return "Hello World"