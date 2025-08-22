
#here api blueprint is defined 
from flask import Blueprint

bp=Blueprint('api', __name__)

from app.api import routes , errors
