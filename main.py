from fastapi import FastAPI

# Initialize the FastAPI application instance
app = FastAPI()

# 1. Root Route (Home Page)
@app.get("/")
def read_root():
    return {"message": "Welcome to my first FastAPI backend!"}

# 2. Path Parameter Route (Dynamic URL)
@app.get("/hello/{name}")
def say_hello(name: str):
    return {"greeting": f"Hello, {name}!", "status": "success"}

# 3. Query Parameter Route (Optional filtering)
@app.get("/search")
def search_items(q: str = "default_query"):
    return {"search_term": q}