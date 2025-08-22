import os
from dotenv import load_dotenv



basedir=os.path.abspath(os.path.dirname(__file__))

#this loads env varibales from .env file in the same direction
env_path=os.path.join(basedir, '.env')
load_dotenv(env_path)


class Config:
#os.environ.get('DATABASE_URL') tryes to get url of database, if it fails
# than we create our own url "sqlite::///basedit/app.db"
    SQLALCHEMY_DATABASE_URI= os.environ.get('DATABASE_URL') or \
        f'postgresql://Mause:HelloWorld12345@db:5432/db?options=-csearch_path%3Dflask_api'
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    SECRET_KEY=os.environ.get('SECRET_KEY') or 'my_super_secret_key'

