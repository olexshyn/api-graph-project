from datetime import datetime, timezone
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db
from flask import url_for


class PaginatedAPIMixin(object):
    @staticmethod 
    def to_collection_dict(query, page, per_page, endpoint, **kwargs):
        resources=db.paginate(query, page=page, per_page=per_page, error_out=False)
        data={
            'items':[item.to_dict() for item in resources.items],
            'meta':{
                'page':page,
                'per_page':per_page,
                'total_pages':resources.pages,
                'total_items':resources.total
            },
            'hypermedia':{
                '_links':{
                    'self':url_for(endpoint, page=page, per_page=per_page, **kwargs),
                    'next':url_for(endpoint, page=page+1, per_page=per_page,**kwargs) if resources.has_next else None,
                    'prev':url_for(endpoint, page=page-1, per_page=per_page, **kwargs) if resources.has_prev else None
                }
            }   
        }   
        return data


#Tag model : tag_id(int, PK) , label(str indexed)
class Tag(PaginatedAPIMixin,db.Model):
    tag_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    label:so.Mapped[str]=so.mapped_column(sa.String(64), index=True)
    notes_of_tags: so.WriteOnlyMapped['NoteTag']=so.relationship(back_populates='tag', passive_deletes=True)
    def __repr__(self):
        return '<Tag {}>'.format(self.label)
    
    def to_dict(self):
        data={
            'id':self.tag_id,
            'label':self.label,
            'notes': [{"note_id":n.note.note_id, "title":n.note.title}for n in db.session.scalars(self.notes_of_tags.select()).all()],
            'hypermedia':{
                '_links':{
                    'self':url_for('api.get_tag', id=self.tag_id)
                }
            }
        }
        return data
    def from_dict(self, data):
        if 'label'in data:
            self.label=data['label']

#explicit foreign keys for multiple relationship to NoteTag
class Note(PaginatedAPIMixin, db.Model):
    note_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    title: so.Mapped[str]=so.mapped_column(sa.String(64), index=True)
    body:so.Mapped[str]=so.mapped_column(sa.Text)
    created_at: so.Mapped[datetime]=so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))
    updated_at: so.Mapped[Optional[datetime]]=so.mapped_column(index=True, default=None,onupdate=lambda:datetime.now(timezone.utc))
    tags_of_notes: so.WriteOnlyMapped['NoteTag']=so.relationship(back_populates='note', passive_deletes=True,  cascade='save-update, merge')
    link_to_target: so.WriteOnlyMapped['Link']=so.relationship(back_populates='source_note', foreign_keys='Link.source_note_id', passive_deletes=True)#point out the foreign key
    link_to_source: so.WriteOnlyMapped['Link']=so.relationship(back_populates='target_note', foreign_keys='Link.target_note_id', passive_deletes=True)#point out the foreign key
    search_vector=so.mapped_column(sa.Text, server_default='', nullable=False, index=True)
    def __repr__(self):
        return '<Title:{}, Body: {}, created at {}>'.format(self.title, self.body, self.created_at)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.update_search_vector()

    def update_search_vector(self):
        self.search_vector=f"{self.title} {self.body}"

   
    @classmethod
    def search(cls, search_term):
        return db.session.scalars(sa.select(cls).where(sa.func.to_tsvector('english', cls.search_vector).match(sa.func.plainto_tsquery('english', search_term), postgresql_regconfig='english')).order_by(sa.func.ts_rank_cd(sa.func.to_tsvector('english', cls.search_vector), sa.func.to_tsquery('english',search_term)).desc()))



    def to_dict(self):
        data={
            'id':self.note_id,
            #we can only print tags with select statement because they are write only mapped
            'tags':[{'tag_id': n.tag.tag_id, 'label':n.tag.label}for n in db.session.scalars(self.tags_of_notes.select()).all()],
            'title': self.title,
            'body': self.body,
            #i don't do a list of links here because i am going to do a separate links get method  later
            'created_at': self.created_at.isoformat(),#isoformat for nicer representation
            #to not get confused with _links (we have the same name for the class)
            'hypermedia':{
                '_links':{
                    'self': url_for('api.get_note', id=self.note_id),
                    'links': url_for('api.get_links', id=self.note_id),
                    'tags':url_for('api.get_tags', id=self.note_id)
                }
            }
        }
        if (self.updated_at):
                data['updated_at']=self.updated_at.isoformat()
        return data
    

        
    #for post/put method
    def from_dict(self, data, new_note=False):
        for field in ['title', 'body']:
            if field in data:
                setattr(self, field, data[field])
        
        if new_note:
            self.created_at=datetime.now(timezone.utc)
        else:
            self.updated_at=datetime.now(timezone.utc)

#this updates seach vector (calles it on from_dict )
@sa.event.listens_for(Note, 'before_update')
def update_search_vector_map(mapper, connection, target):
    target.update_search_vector()



class Link(PaginatedAPIMixin,db.Model):
    link_id: so.Mapped[int]= so.mapped_column(primary_key=True)
    source_note_id:so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id), index=True)
    source_note: so.Mapped[Note]= so.relationship(back_populates='link_to_target', foreign_keys=[source_note_id]) #what is foreign key that we repreasent
    target_note_id:so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id), index=True)
    target_note: so.Mapped[Note]= so.relationship(back_populates='link_to_source', foreign_keys=[target_note_id])# what is foreign key that we represent
    __table_args__=(sa.UniqueConstraint('source_note_id', 'target_note_id', name='unique_source_target'),)

#__repr__ must return string to_dict() must return sictionary
    def __repr__(self):
        return '<a link from {} to {}>'.format(self.source_note, self.target_note)
    
    def to_dict(self):
        data={
            'id':self.link_id,
            'source_note': self.source_note_id,
            'target_note': self.target_note_id,
            'hypermedia':{
                '_links':{
                    'self':url_for('api.get_link', id=self.link_id),
                    'source':url_for('api.get_note', id=self.source_note_id),
                    'target':url_for('api.get_note', id=self.target_note_id)
                }
            }
        }
        return data
    

    
    #only to create a new link between two notes (no put only post)
    def from_dict(self,data):
        #note : there must exist notes to create a link inbetween, 
        #hope my error.py handels that but need to test
        for field in ['source_note_id', 'target_note_id']:
            setattr(self, field, data[field])


#notetag_id int, note_id int(NN), tag_id int(NN)
class NoteTag(db.Model):
    notetag_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    tag_id: so.Mapped[int]=so.mapped_column(sa.ForeignKey(Tag.tag_id))
    tag: so.Mapped[Tag]=so.relationship(back_populates='notes_of_tags',passive_deletes=True)
    note_id: so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id))
    note: so.Mapped[Note]=so.relationship(back_populates='tags_of_notes')
    #we want each pair of note and tag to be unique therefore we use unique contraint,very important- must be a tuple
    __table_args__=(sa.UniqueConstraint('note_id','tag_id', name='unique_note_tag'),)# name is not needed but added for testing
    def __repr__(self):
        return '<a note {} is tagged with {}>'.format(self.note , self.tag)
    
    def to_dict(self):
        data={
            'notetag_id':self.notetag_id,
            'note_id': self.note_id,
            'tag_id':self.tag_id ,

            'hypermedia':{
                '_links':{
                    'self':url_for('api.get_notetag', id=self.notetag_id),
                    'note':url_for('api.get_note',id=self.note_id),
                    'tag': url_for('api.get_tag',id=self.tag_id)
                }
            }
        }
        return data
    #we dont ever update notetag, we only create new one
    def from_dict(self, data):
        for field in ['note_id', 'tag_id'] :
            setattr(self,field, data[field])
            

