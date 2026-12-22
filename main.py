from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import Base, Contact, engine

app = FastAPI()
Base.metadata.create_all(engine)

@app.get("/hello")
def hello():
    return {"message": "Hello, Bayan"}

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

@app.post("/contact")
def contact(form: ContactForm):
    with Session(engine) as session:
        row = Contact(name=form.name, email=form.email, message=form.message)
        session.add(row)
        session.commit()
        return {"saved": True, "id": row.id}