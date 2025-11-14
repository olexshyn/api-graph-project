## Personal Knowledge Graph API

Hello, this is my second project, a Flask app I made for my portfolio. It basically manages Notes with the use of Links and Tags. 
You can tag each note(basically orginazing them into one category). Links describe a connection between Notes(like a parent-child connection).

This project has a lot of room for development.

## What this project is about?

This app is just a simple web thingy where you can create, read, updateand delete nodes. I have a bunch of endpoints
that are created for Links/Tags, but I will describe them later in this Readme(at this point, I already regret that I did not start doing the Readme 
from the beginning of the project). I built it with Flask, Flask-SQLAlchemy to talk to the database, Flask-Migrate to handle database changes 
and SQLite as the database.

## Features
 This database actually includes Notes, Tags, Links and NoteTags models. NoteTags I have used for relationships between Tag and a Note.
   I am aware that it is making my database more complicated. However, I wanted to use it purely to learn how to manage more complex databases.


   
## What do you need 
Python 3.11 and install everything from requirements.txt! pretty simple .


## 🚀 Quickstart

 There are helper scripts written with help of Open AI: run_demo.bat for Windows(just double click in the file manager) and run_demo.sh for Linux/macOS. If you use Linux/macOS  you need to do that:

```
 chmod +x run_demo.sh    
 ./run_demo.sh
```

 this will run the script for you




API runs on http://127.0.0.1:5000/api
http://127.0.0.1:5000/api/notes will automatically give you JSON of all notes that exist

Here is how to run automated tests:

```
python -m unittest test_api.py -v
```
there are 12 test in total, you can look into them in test_api.py







## API routes:
   - GET /notes  lists all notes with pagination                                     (get_notes())
   - GET /notes/<id> gets one note by ID                                            get_note(note_id)
   - GET /links/<id> gets one link by id                                            get_link()
   - GET /notes/<id>/links lists links for a note with pagination                    get_links(note_id),
   - GET /notes/<id>/tags lists tags for a note with pagination                     get_tags(note_id)
   - GET /tags/<id>  get one tag by ID                                               get_tag(tag_Id)
   - GET /notetag/<id>  gets one NoteTag by ID                                       get_notetag(notetag_id)
   
   ---------------------------------------------------------------------------------------------------------- 
   - POST /tags creates a new tag that needs a unique label                          create_tag()
   - POST /notes creates a new note that needs a title and body                      create_note()
   - POST /notetags links existing note and existing tag(needs note_id, tag_id)      create_notetag()
   - POST /links creates a link between notes (source_id target_id)                 create_link()
   ----------------------------------------------------------------------------------------------------------
   - PUT /notes/<id>  updates a note by id                                          update_note(id)
   ---------------------------------------------------------------------------------------------------------
   -  DELETE /notes/<id>                                                            delete_note(id)



## EXAMPLE OF USE 
Examples of use are in the separate pdf file of this project which is named endpoint_examples.pdf. Examples are using the HTTP library.
## What is inside
```
api-graph-project/
├── app/              
│   ├── __init__.py   # sets up the Flask app and connects everything
│   ├── api/         # where my API lives
│   │   ├── __init__.py  # Sets up the API blueprint
│   │   ├── routes.py   # API routes 
│   │   └── errors.py   # handles errors like 400 or 500—super useful!
│   ├── models.py    # my database tables: Note, Tag, and NoteTag
│   ├── routes.py    # Has my "Hello World" page and /user route(currently disabled)
|   |—— run.py            #to start the file without import messes
├── .env              environmental variables
├── .gitignore        #keeps unwanted files out of git
├── api-graph.py     # the main file that starts the app
├── config.py        # where I keep settings like database info
├── db_diagram.pdf   # the db diagram of my models with the relationships between them. 
├── requirements.txt # lists all the Python packages I need
├── test_api.py      #TESTS GENERATED WITH HELP OF AI
├── run_demo.bat     #double click in file manager if you work on windows  (AI wrritten)
├── run_demo.sh      #if you work on Linux/macOS look up the quickstart section at the top of my README  (AI wrritten)
```






##  Why have I switched from Postgre to sqlite?
It was really challenging to create docker image of my project
and i did not want a user to install Postgre manually, that is why I have decided to use an easier alternative (this was also used in Flask Epic Tutorial from Miguel that I have used)
That is also why all search routes /search tests in test_api are removed - they were written for the postgre version of this project. 



## Changing Stuff 
 This project is designed to be easily modified , so you can switch from SQLite to PostgreSQL by simply editing ".env" and "config.py". Then just re-run 
 ```
 python create_db.py
 ```
 You can add new enteties in models.py, routes at "app/api/routes.py".if you want to update seeding data it is located in create_db.py(seed_example()). To adjust environment variables(like SECRET_KEY SQLACHEMY_DATABASE_URL or FLASK_ENV) use ".env" or "config.py"

## Making it better:
Ideas for improvement:
1.Would be cool for it to have simple Frontend.
2. Reintroduce advanced search using PostgreSQL
3. Docker Support .I have personally struggled a lot with it to the point of dropping this idea. Very sad :(.


## License:
MIT. I just figured I did not add the license file for my previous project.oops.

