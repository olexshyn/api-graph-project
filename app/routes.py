from flask import current_app as app
from app import db



@app.route('/')
@app.route('/user')
def user():
   return "Hello World"