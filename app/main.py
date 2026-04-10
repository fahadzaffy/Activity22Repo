from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def read_root(): 
    return {"message": "Hello CI/CD"}

#testing again need small change