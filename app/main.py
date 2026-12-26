from fastapi import FastAPI
app = FastAPI(
    title ="FastAPI Learning",
    description="My first FastAPI application",
    version="1.0.0"

)

@app.get ("/")
def home ():
    return{"message":"Hello FastAPI"}
