from app import create_app, db
from config import Config
def seed_example(app):
    from app.models import Note, Tag, NoteTag, Link
    with app.app_context():
        has_note=db.session.scalar(db.select(Note).limit(1))
        if not has_note:
            n1=Note(title="example 1", body="this one is example 1  note")
            n2=Note(title="example 2", body="this one is example 2 note")
            t1=Tag(label="example")
            db.session.add_all([n1,n2,t1])
            db.session.commit()
            try:
                nt=NoteTag(note_id=n1.note_id, tag_id=t1.tag_id)
                db.session.add(nt)
                db.session.commit()
            except Exception:
                db.session.rollback()
            print("Seeded example data")
def main():
    app=create_app(Config)
    with app.app_context():
        print("Creating some tables if there is none")
        db.create_all()
        print("Tables are created.")
        seed_example(app)
        print("Databse is ready")
if __name__ =="__main__":
    main()