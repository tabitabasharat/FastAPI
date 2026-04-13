from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app = FastAPI()

@app.get('/')
def home():
    return {"mesg":"home page"}

@app.get('/greet')
def greet():
    return{
        'msg':"hellow world"
    } 

@app.get('/greet/{name}') # in path if we add id here then in our localhost we gonna defie it like eg /greet/tabita suppose but if we dont add id here in this line and add it the func() param then it will cll it as qurey param then we need to add ? with it and it'd be like /greet/?name=tabita#
def greetFullname(name:str,age:Optional[int] = None       ):
    return {"msg":f"hello its {name} and you are {age} yrs"}


class Student(BaseModel):
    name:str
    age:int
    roll:int

@app.post('/create_std')
def create_std(std:Student):
    return {
        'name':std.name,
        'age':std.age,
        'roll':std.roll
    }