## Personal Knowledge Graph API

Hello, this is my second project, a Flask app I made for my portfolio. It basically manages Notes with the use of Links and Tags. 
You can tag each note(basically orginazing them into one category). Links describe a connection between Notes(like a parent-child connection).
I used Flask, some PostgreSQL, and Docker for this project to make it work. I am kinda proud of it, because I killed a lot of time creating it, but I also know that this 
project has room for development.

## What this project is about?

This app is just a simple web thingy where you can create, read, update, search for and delete nodes. I have a bunch of endpoints
that are created for Links/Tags, but I will describe them later in this Readme(at this point, I already regret that I did not start doing the Readme 
from the beginning of the project). I built it with Flask, Flask-SQLAlchemy to talk to the database, Flask-Migrate to handle database changes 
and PostgreSQL as the database. Everything runs in Docker, which makes it easier to set up.

## Features
1. This database actually includes Notes, Tags, Links and NoteTags models. NoteTags I have used for realtionships between Tag and a Note.
   I am aware that it is making my database more complicated. However, I wanted to use it purely to learn how to manage more complex databases.

2. Docker containers so it works the same everywhere(I sure hope so). Actually, I did resolve some issues in the images that the
Docker Scout was pointing to so~. If you want to learn which issues exactly, there are some comments available in the Dockerfile in
this repo. 

  Docker images
  I made this project available as pre-built Docker images on Docker Hub
  
  -App:[olexshyn/api-graph-project-app:latest] https://hub.docker.com/repository/docker/olexshyn/api-graph-project-app/general
  -Database[postgres:13] https://hub.docker.com/repository/docker/olexshyn/postgres/general 
  
  ## How to run
  ```
  docker-compose up
   ```
## What do you need 
Docker and Docker Compose and a little bit of know-how with Python and databases(I do not know how I am still alive after PostgreSQL experiene :) )


## If you want to use the code instead of the image:)
```
  git clone https://github.com/olexshyn/api-graph-project.git
  
  cd api-graph-project
```
then use:
```
  docker-compose up --build
```
It must work on the first run, but if it does not work:
```
  docker-compose exec app flask db init
  
  docker-compose exec app flask db migrate
  
  docker-compose exec app flask db upgrade
```
## API routes:
   - GET /notes  lists all notes with pagination                                     (get_notes())
   - GET /notes/<id> gets one note by ID                                            get_note(note_id)
   - GET /links/<id> gets one link by id                                            get_link()
   - GET /notes/<id>/links lists links for a note with pagination                    get_links(note_id),
   - GET /notes/<id>/tags lists tags for a note with pagination                     get_tags(note_id)
   - GET /tags/<id>  get one tag by ID                                               get_tag(tag_Id)
   - GET /notetag/<id>  gets one NoteTag by ID                                       get_notetag(notetag_id)
   - GET /notes/search searches notes by title or body with pagination and links     search_note()
   ---------------------------------------------------------------------------------------------------------- 
   - POST /tags creates a new tag that needs a unique label                          create_tag()
   - POST /notes creates a new note that needs title and body                      create_note()
   - POST /notetags links existing note and exitsing tag(needs note_id tag_id)      create_notetag()
   - POST /links creates a link between notes (source_id target_id)                 create_link()
   ----------------------------------------------------------------------------------------------------------
   - PUT /notes/<id>  updates a note by id                                          update_note(id)
   ---------------------------------------------------------------------------------------------------------
   -  DELETE /notes/<id>                                                            delete_note(id)
##EXAMPLE OF USE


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
├── .dockeringore     #the files that Docker ignores when building
├── .env              environmental variables
├── .flaskenv        #flask environmental variables
├── .gitignore        #keeps unwanted files out of git
├── api-graph.py     # the main file that starts the app
├── config.py        # where I keep settings like database info
├── db_diagram.pdf   # the db diagram of my models with the relationships between them. 
├── docker-compose.yml   #  describes how to compose images of app and database separately
├── requirements.txt # lists all the Python packages I need
├── Dockerfile       # tels Docker how to build my app(and a little bit more vulnurabilities of image comments)
├── docker-compose.yml #manages the app and database containers
└── README.md        # this file—you’re reading it
├── test_api.py      #TESTS GENERATED WITH HELP OF AI
```



#need to check if the structure is right and of course add examples




## Why have I switched from Postgre to sqlite?
It was really challanging to create docker image of my project
and i did not want a user to install Postgre manually, that is why I have decided to use easier alternative (this was also used in Flask Epic Tutorial from Miguel that I have used)
That is also why all search routes /search tests in test_api are removed - they were written for the postgre version of this project. 



## Changing Stuff 
  you can change config.py if you want different settings. In docker-compose.yml, there is now an environment:
      - POSTGRES_USER=postgres
      - POSTGRES_DB=db
      - POSTGRES_HOST_AUTH_METHOD=trust,
  something like that. That means that whoever want can access the database without a password.
  To add a password, remove trudt and ad  POSTGRES_PASSWORD=yourpassword, then update URLs in config.py and Dockerfile. Be careful- check all files.


## Making it better:
Run:
docker-compose exec app flask shell
to play with the database.
If you want, you can optimize the NoteTags model(so everything works without it), add more routes or exterminate image vulnurabilities.
I know this project has A LOT of room for improvement. I am sure you will find something to fix.

## License:
MIT. I just figured I did not add the license file for my previous project.oops.

