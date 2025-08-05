from datetime import datetime, timezone
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db

#tag_id int-primary key, label str
class Tag(db.Model):
    tag_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    label:so.Mapped[str]=so.mapped_column(sa.String(64), index=True)
    notes_of_tags: so.WriteOnlyMapped['NoteTag']=so.relationship(back_populates='tag')
    def __repr__(self):
        return '<Tag {}>'.format(self.label)



#we should tell the compiler explicitelly which foreign keys are used because note-link have two different relationships
class Note(db.Model):
    note_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    title: so.Mapped[str]=so.mapped_column(sa.String(64), index=True)
    body:so.Mapped[str]=so.mapped_column(sa.Text)
    created_at: so.Mapped[datetime]=so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))
    updated_at: so.Mapped[Optional[datetime]]=so.mapped_column(index=True, default=None,onupdate=lambda:datetime.now(timezone.utc))
    tags_of_notes: so.WriteOnlyMapped['NoteTag']=so.relationship(back_populates='note')
    link_to_target: so.WriteOnlyMapped['Link']=so.relationship(back_populates='source_note', foreign_keys='Link.source_note_id')#point out the foreign key
    link_to_source: so.WriteOnlyMapped['Link']=so.relationship(back_populates='target_note', foreign_keys='Link.target_note_id')#point out the foreign key

    def __repr__(self):
        return '<Title:{}, Body: {}, created at {}>'.format(self.title, self.body, self.created_at)


class Link(db.Model):
    link_id: so.Mapped[int]= so.mapped_column(primary_key=True)
    source_note_id:so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id), index=True)
    source_note: so.Mapped[Note]= so.relationship(back_populates='link_to_target', foreign_keys=[source_note_id]) #what is foreign key that we repreasent
    target_note_id:so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id), index=True)
    target_note: so.Mapped[Note]= so.relationship(back_populates='link_to_source', foreign_keys=[target_note_id])# what is foreign key that we represent
    __table_args__=(sa.UniqueConstraint('source_note_id', 'target_note_id', name='unique_source_target'),)

    def __repr__(self):
        return '<link inbetween note {} and {}>'.format(self.source_note,self.target_note )

#notetag_id int, note_id int(NN), tag_id int(NN)
class NoteTag(db.Model):
    notetag_id: so.Mapped[int]=so.mapped_column(primary_key=True)
    tag_id: so.Mapped[int]=so.mapped_column(sa.ForeignKey(Tag.tag_id))
    tag: so.Mapped[Tag]=so.relationship(back_populates='notes_of_tags')
    note_id: so.Mapped[int]=so.mapped_column(sa.ForeignKey(Note.note_id))
    note: so.Mapped[Note]=so.relationship(back_populates='tags_of_notes')
    #we want each pair of note and tag to be unique therefore we use unique contraint,very important- must be a tuple
    __table_args__=(sa.UniqueConstraint('note_id','tag_id', name='unique_note_tag'),)# name is not needed but added for testing
    def __repr__(self):
        return '<a note {} is tagged withj {}>'.format(self.note , self.tag)
#how do i describe update_at? i dont want it initialized at the start. are all of entries mandatory if i dont wrie optionsl
#is everything alright with where i say that somethijng is uniqie . do string shave appropriate size
