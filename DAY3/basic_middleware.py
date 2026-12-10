
# Import FastAPI to create our backend application.
from fastapi import FastAPI

# Import Request to access incoming HTTP request information.
from fastapi import Request

# Create our FastAPI application.
app = FastAPI()


# Register custom HTTP middleware with our FastAPI application.
@app.middleware("http")

# Define an asynchronous middleware function.
# request contains the incoming HTTP request.
# call_next allows the request to continue to the route.
async def log_requests(request: Request, call_next):

    # Print the HTTP method and URL of the incoming request.
    print(f"Incoming request: {request.method} {request.url}")

    # Pass the request forward and wait for the response.
    response = await call_next(request)

    # Print the HTTP status code returned by the route.
    print(f"Response status: {response.status_code}")

    # Return the response to the client.
    return response


# Create a GET endpoint for the home page.
@app.get("/")
# Define the home route handler.
async def home():

    # Return a welcome message.
    return {"message": "Welcome to Learning API Server"}


# Create a GET endpoint to test another route.
@app.get("/hello")
# Define the hello route handler.
async def hello():

    # Return a simple message.
    return {"message": "Hello! Middleware is working."}


# Create a POST endpoint to test incoming request bodies.
@app.post("/notes")
# Define the create note route handler.
async def create_note(note: dict):

    # Return the note received from the client.
    return {
        "message": "Note received successfully",
        "note": note
    }
