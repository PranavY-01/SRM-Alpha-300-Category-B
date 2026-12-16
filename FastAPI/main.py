from fastapi import FastAPI

app = FastAPI()

# request Get method url: "/"

@app.get("/")
def read_root():
    return { "message": "Hello World!" }

@app.get("/post")
def get_post():
    return { "data": "This is a post!" }

@app.post("/create")
def create_post():
    return { "message": "Post created successfully!" }