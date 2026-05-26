# Develop a simple contact form application with input fields for Name, 
# Email, and Message. The submitted data should be securely stored in a 
# database.


from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy.orm import sessionmaker, Session



DATABASE_URL ="sqlite:///./contacts.db"

engine=create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal=sessionmaker(bind=engine)

Base=declarative_base()

app=FastAPI(
    title="Contact Form API",

)

class contact(Base):
    __tablename__="contacts"

    id=Column(Integer,primary_key=True, index=True)
    name=Column(String(50),nullable=False)
    email=Column(String(100), nullable=False)
    message=Column(Text, nullable=False)

Base.metadata.create_all(bind=engine)

class contact_create(BaseModel):
    name:str
    email:EmailStr
    message:str


class contact_response(BaseModel):
    id:int
    name:str
    email:EmailStr
    message:str

    class Config:
        from_attributes = True


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()




@app.post("/Create_contact", response_model=contact_response)
def create(contact_data:contact_create, db:Session=Depends(get_db)):
    new_contact=contact(
        name=contact_data.name,
        email=contact_data.email,
        message=contact_data.message
    )
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)
    return new_contact