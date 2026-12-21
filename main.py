from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message": "Hello, Bayan"}

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

@app.post("/contact")
def contact(form: ContactForm):
    return {"received": True, "from": form.name, "message": form.message}    