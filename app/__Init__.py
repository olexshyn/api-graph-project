from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
db=SQLAlchemy()
migrate=Migrate()

def create_app(config_class=None):
    app = Flask(__name__)
    if config_class is None:
        from config import Config
        app.config.from_object(Config)
    else:
        app.config.from_object(config_class)
    db.init_app(app)
    migrate.init_app(app, db)
    
    from app.api import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    @app.shell_context_processor  ##did it for debugging, otherwise does not work in the shell :(
    def make_shell_context():
        from app.models import Note, Tag , NoteTag
        shell_context={}
        shell_context['db']=db
        shell_context['Note']=Note
        shell_context['Tag']=Tag
        shell_context['NoteTag']=NoteTag
        return shell_context
    



    return app

