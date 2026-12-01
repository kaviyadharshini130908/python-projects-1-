
from fastapi import FastAPI, Depends
app = FastAPI()
def get_user():
    return {
        "name": "Priya",
        "department": "AIML"
    }
@app.get("/profile")
def get_profile(user: dict = Depends(get_user)):
    return user
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
