
from fastapi import FastAPI
import asyncio
app = FastAPI()
@app.get("/normal")
def normal_function():
    return {"message": "This is a normal function"}
@app.get("/async")
async def async_function():
    await asyncio.sleep(2)
    return {"message": "This is an async function"}
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
