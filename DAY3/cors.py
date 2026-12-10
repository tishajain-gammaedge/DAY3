# Import CORS middleware from FastAPI.
from fastapi.middleware.cors import CORSMiddleware

# Create our FastAPI application.
app = FastAPI()

# Register CORS middleware with our application.
app.add_middleware(
    # Specify the CORS middleware class.
    CORSMiddleware,

    # Allow requests from this frontend origin.
    allow_origins=["http://localhost:3000"],

    # Allow cookies and other credential-based browser requests.
    allow_credentials=True,

    # Specify which HTTP methods the frontend can use.
    allow_methods=["GET", "POST", "PUT", "DELETE"],

    # Allow request headers such as Content-Type and Authorization.
    allow_headers=["*"]
)