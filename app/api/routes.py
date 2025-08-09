from app.api import bp
from app.models  import Note, Link, NoteTag, Tag
from app import db
import sqlalchemy as sa
from flask import request, url_for
from app.api.errors import bad_request
#GET /notes – list all notes
@bp.route('/api/notes', methods=['GET'])
def get_notes():
    page=request.args.get('page',1, type=int)
    per_page=min(request.args.get('per_page',10, type=int),100)
    return Note.to_collection_dict(sa.select(Note), page, per_page, 'api.get_notes')

#GET /notes/:id – get one note
@bp.route('/api/notes/<int:id>', methods=['GET'])
def get_note(id):
    return db.get_or_404(Note, id).to_dict()

@bp.route('/api/links/<int:id>', methods=['GET'])
def get_link(id):
    return db.get_or_404(Link, id).to_dict()

#GET /notes/:id/links – get all links from a note
@bp.route('/api/notes/<int:id>/links', methods=['GET'])
def get_links(id):
    note=db.get_or_404(Note, id)
    page=request.args.get('page',1, type=int)
    per_page=min(request.args.get('per_page',10,type=int),100)

    #literally SQL statement here SELECT * FROM Link Where ..... ORDER BY id
    links_query=sa.select(Link).where((Link.source_note_id==id)|(Link.target_note_id==id)).order_by(Link.link_id)


    return Link.to_collection_dict(links_query,page,per_page,'api.get_links',id=id)

@bp.route('/api/<int:id>/tags',methods=['GET'])
def get_tag(id):
    return db.get_or_404(Tag, id).to_dict()


@bp.route('/api/notetags/<int:id>', methods=['GET'])
def get_notetag(id):
    return db.get_or_404(  NoteTag, id).to_dict()


#YEY ALL GETs ARE DONE

@bp.route('/api/tags', methods=['POST'])
def create_tag():
    data=request.get_json()
    if 'label' not in data :
        return bad_request('tag must have a label')
    if db.session.scalar(sa.select(Tag).where(Tag.label==data['label'])):
        return bad_request('label must be unique')
    tag=Tag()
    tag.from_dict(data)
    db.session.add(tag)
    db.session.commit()
    return tag.to_dict(), 201, {'Location':url_for('api.get_tag', id=tag.tag_id)}

#POST /notes – create a note
@bp.route('/api/notes', methods=['POST'])
def create_note():
    data=request.get_json()
    if 'title' not in data or 'body' not in data :
        return bad_request('must include title and body fields')
    if db.session.scalar(sa.select(Note).where(Note.title==data['title'])):
        return bad_request('please use the unique title')
    
    note=Note()
    note.from_dict(data, new_note=True)
    db.session.add(note)
    db.session.commit()
    return note.to_dict(), 201, {'Location':url_for('api.get_note', id=note.note_id)}
    
#POST /notes – create a note
#it works so dont freaking touch
@bp.route('/api/notetags', methods=['POST'])
def create_notetag():
   
    data = request.get_json()
   
    if not data or 'note_id' not in data or 'tag_id' not in data:
        return bad_request('must include both note_id and tag_id fields')

    if not db.session.scalar(sa.select(Note).where(Note.note_id==data['note_id'])):
        return bad_request('the id for note must be valid')   



    if not db.session.scalar(sa.select(Tag).where(Tag.tag_id==data['tag_id'])):
        return bad_request('the id for tag must be valid')  
    
  
  
    
    if db.session.scalar( sa.select(1).where(NoteTag.note_id == data['note_id']).where(NoteTag.tag_id == data['tag_id'])):
        return bad_request('this tag is already assigned to the note')
    
   
    notetag = NoteTag()
    notetag.from_dict(data)
    db.session.add(notetag)
    db.session.commit()
    
    # 7. Return success response
    return {
        'notetag_id': notetag.notetag_id,
        'note_id': notetag.note_id,
        'tag_id': notetag.tag_id,
        'message': 'Tag successfully assigned to note'
    }, 201, {'Location': url_for('api.get_notetag', id=notetag.notetag_id)}

#debugging is too stresfull....

#POST /links – create a link between notes
@bp.route('/api/links', methods=['POST'])
def create_link():
    data=request.get_json()
    if 'source_note_id' not in data or 'target_note_id' not in data :
        return bad_request('must include source_note_id and target_note_id id\'s fields')
    if data['source_note_id']==data['target_note_id']:
        return bad_request('the note can not be linked to itself')
    if db.session.scalar(sa.select(Link).where((Link.source_note_id==data['source_note_id'])&(Link.target_note_id==data['target_note_id']))):
        return bad_request('please add the link that does not already exist')
    
    link=Link()
    link.from_dict(data)
    db.session.add(link)
    db.session.commit()
    return link.to_dict(), 201, {'Location':url_for('api.get_link', id=link.link_id)}



#YEY ALL POST REQUESTS ARE READY

#PUT /notes/:id – update note
@bp.route('/api/notes/<int:id>', methods=['PUT'])
def update_note(id):
    note=db.get_or_404(Note, id)
    data=request.get_json()
    if 'title' in data and data['title']!= note.title and db.session.scalar(sa.select(Note).where(Note.title==data['title'])):
        return bad_request('please use a different title')
    note.from_dict(data)
    db.session.commit()
    return note.to_dict()


#YEY ALL PUT REQUESTS ARE READY



#DELETE /notes/:id – delete note
@bp.route('/api/notes/<int:id>', methods=['DELETE'])
def delete_note(id):
    note= db.get_or_404(Note, id)
    #first we are deleting links, delete_links is info about this opration
    delete_links=db.session.execute(sa.delete(Link).where((Link.source_note_id==note.note_id)| (Link.target_note_id==note.note_id)))

#this checks if deletion was successfull,rowcount is how many rows where affected by 
    delete_nt=db.session.execute(sa.delete(NoteTag).where(NoteTag.note_id==note.note_id))
    if delete_nt.rowcount==-1:
        db.session.rollback() #rollback undoes all uncommited changes
        return bad_request('failed to delete related notetags')
    if delete_links.rowcount==-1:
        db.session.rollback() #rollback undoes all uncommited changes
        return bad_request('failed to delete related links')



    db.session.delete(note)
    db.session.commit()
    if not db.session.is_active: #checks if session is valid
        return bad_request('database commit failed :(')
    #204-now content
    return '', 204


#what should we do with tags? should we add them when we create note? should we  add them manually each time?

