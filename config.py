import os


basedir=os.path.abspath(os.path.dirname(__file__))

class Config:
#os.envorin.get('DATABASE_URL') tryes to get url of database, if it fails
# than we create our own url "sqlite::///basedit/app.db"
    SQLALCHEMY_DATABASE_URI= os.environ.get('DATABASE_URL') or \
        'sqlite:///'+os.path.join(basedir, 'app.db')