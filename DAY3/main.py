# Import Request so that middleware can access incoming HTTP request information.
from fastapi import FastAPI, Request
import asyncio, time 

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.middleware("http")
async def log_request(request: Request, call_next):
    print(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    print(f"Response status code: {response.status_code}")
    return response 

notes = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "content": "Understand backend routing"
    },
    {
        "id": 2,
        "title": "Learn Python",
        "content": "Understand asynchronous programming"
    }
]
#Routing practice 
#static routing

@app.get("/all_items")
async def get_all_items():
    return notes


#dynamic routing
# @app.get("/items/{item_id}")
#     def get_item(item_id: int):
#         return {"item_id": item_id}



#sync async practice
@app.get("/sync")
def sync_endpoint():
    print("Sync request received")
    time.sleep(5)  # Simulate a blocking operation
    return {"message": "This is a synchronous response after 5 seconds"}

# @app.get("/async")
async def async_endpoint():
    print("async request received")
    asyncio.sleep(5)  # Simulate a non-blocking operation
    return {"message": "This is an asynchronous response after 5 seconds"}