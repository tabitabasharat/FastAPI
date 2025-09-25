from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
from unicorn import uvicorn

app = FastAPI()


@app.get('/blog')

def  index(limit=10, published:bool = True, sort: Optional[str] = None):
    if published:
      return {'data': f'{limit} published blog list'}
    else:
      return {'data': f'{limit} all blog list'}



@app.get('/blog/unpublished') 
def unpublished():
    return {'data':"all unpublished blogs"}



@app.get('/blog/{id}')

def show(id:int):
    return {'data': id}


@app.get('/blog/{id}/comments')

def comments(id, limt=10):
    return{
        "data":  {
            "commets":id,
            } 
    }

class Blog (BaseModel):
    title: str
    body: str
    published: Optional[bool]
    tags: list[str] = []
   
    
@app.post('/blog')
def create_blog(requset:Blog):
    return {'data': f'blog is created with title as {requset.title}'}

# if __name__ == "__main__":
#     uvicorn.run(app, host='127.0.01',port ="9000")