#for future debugging :if error appears it is probably not here (checl in app/__init__ for circular inputs)
from app import create_app

from config import Config
app=create_app(Config)

#is runs app on 0.0.0.0.:5000 and this line is created for docker compatibility(it does not run otherwise :(  ))
if __name__=='__main__':
    print("Registered routes:")
    for rule in app.url_map.iter_rules():
        print(rule)
    app.run(host='0.0.0.0', port=5000)
    
