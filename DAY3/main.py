from fastapi import FastAPI
import asyncio, time 

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/sync")
def sync_endpoint():
    print("Sync request received")
    time.sleep(5)  # Simulate a blocking operation
    return {"message": "This is a synchronous response after 5 seconds"}

@app.get("/async")
async def async_endpoint():
    print("async request received")
    asyncio.sleep(5)  # Simulate a non-blocking operation
    return {"message": "This is an asynchronous response after 5 seconds"}