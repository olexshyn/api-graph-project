from app import app

@app.route('/')
@app.route('/user')
def user():
   return "Hello World"