
# Import FastAPI to create our backend application.
from fastapi import FastAPI

# Import HTTPException to return authentication errors.
from fastapi import HTTPException

# Import Depends to execute authentication functions before routes.
from fastapi import Depends

# Import OAuth2PasswordBearer to extract Bearer tokens from requests.
from fastapi.security import OAuth2PasswordBearer

# Import OAuth2PasswordRequestForm to receive username and password.
from fastapi.security import OAuth2PasswordRequestForm

# Import jwt to create and decode JWT tokens.
from jose import jwt

# Import JWTError to handle invalid JWT tokens.
from jose.exceptions import JWTError

# Import datetime and timedelta to set token expiration.
from datetime import datetime, timedelta, timezone


# Create our FastAPI application.
app = FastAPI()


# Define the secret key used to sign and verify JWT tokens.
SECRET_KEY = "my-super-secret-key-change-this"

# Define the algorithm used to sign the JWT.
ALGORITHM = "HS256"

# Define how long the access token remains valid.
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# Define our demo username.
fake_username = "admin"

# Define our demo password.
fake_password = "12345"


# Create an OAuth2 bearer token extractor.
# It tells FastAPI that the login endpoint is /login.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# Define a function to create JWT access tokens.
def create_access_token(data: dict):

    # Make a copy of the data that will be stored in the token.
    to_encode = data.copy()

    # Calculate when the token should expire.
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    # Add the expiration time to the token payload.
    to_encode.update({"exp": expire})

    # Generate a signed JWT using our secret key and algorithm.
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    # Return the generated JWT.
    return encoded_jwt


# Create the login endpoint.
@app.post("/login")

# Define the login route handler.
async def login(form_data: OAuth2PasswordRequestForm = Depends()):

    # Check whether the submitted username or password is incorrect.
    if (
        form_data.username != fake_username
        or form_data.password != fake_password
    ):

        # Reject the login if the credentials are incorrect.
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Create a JWT containing the authenticated user's username.
    access_token = create_access_token(
        data={"sub": form_data.username}
    )

    # Return the access token to the client.
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Define a function to identify the current authenticated user.
async def get_current_user(token: str = Depends(oauth2_scheme)):

    # Start a try block to handle invalid or expired tokens.
    try:

        # Decode the JWT and verify its signature and expiration.
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # Read the username from the token's subject claim.
        username = payload.get("sub")

        # Check whether the token contains a username.
        if username is None:

            # Reject the token if the username is missing.
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        # Return the username extracted from the token.
        return username

    # Handle JWT decoding, signature, and expiration errors.
    except JWTError:

        # Reject the request if the token is invalid or expired.
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# Create a protected GET endpoint.
@app.get("/protected")

# Define the protected route handler.
# FastAPI runs get_current_user before executing this function.
async def protected_route(
    current_user: str = Depends(get_current_user)
):

    # Return a message for the authenticated user.
    return {
        "message": "You have accessed a protected route",
        "user": current_user
    }


# Create a simple home endpoint.
@app.get("/")

# Define the home route handler.
async def home():

    # Return a welcome message.
    return {
        "message": "Welcome to JWT Authentication"
    }
