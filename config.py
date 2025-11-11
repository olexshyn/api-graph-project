import os
from dotenv import load_dotenv
from pathlib import Path


basedir=Path(__file__).resolve().parent

#this loads env varibales from .env file in the same direction
env_path=os.path.join(basedir, '.env')
load_dotenv(env_path)


class Config:
#os.environ.get('DATABASE_URL') tryes to get url of database, if it fails
# than we create our own url "sqlite::///basedit/app.db"
    default_sqlite = f"sqlite:///{(basedir / 'instance' / 'app.db').as_posix()}"

    SQLALCHEMY_DATABASE_URI= os.environ.get('DATABASE_URL') or default_sqlite
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    SECRET_KEY=os.environ.get('SECRET_KEY') or 'my_super_secret_key'

