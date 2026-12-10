from fastapi import FastAPI, Request

app = FastAPI()


# -------------------------------
# MIDDLEWARE 1: REQUEST LOGGING
# -------------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"[M1] Incoming request: {request.method} {request.url.path}")
    response = await call_next(request)
    print(f"[M1] Outgoing response status: {response.status_code}")
    return response


# -------------------------------
# MIDDLEWARE 2: CLIENT & HEADERS
# -------------------------------
@app.middleware("http")
async def inspect_client(request: Request, call_next):
    client_host = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")
    print(f"[M2] Client IP: {client_host} | User-Agent: {user_agent}")
    response = await call_next(request)
    print("[M2] Finished post-route step")
    return response


# -------------------------------
# MIDDLEWARE 3: ROUTE TRACE
# -------------------------------
@app.middleware("http")
async def trace_route_execution(request: Request, call_next):
    print(f"[M3] Passing request to next step: {request.url.path}")
    response = await call_next(request)
    print(f"[M3] Received response from next step: {request.url.path}")
    return response


# -------------------------------
# API ROUTES
# -------------------------------
@app.get("/")
async def home():
    print("[ROUTE] Running home()")
    return {"message": "Welcome to Learning API Server"}


@app.get("/hello")
async def hello():
    print("[ROUTE] Running hello()")
    return {"message": "Hello! Multiple print middlewares are working."}


@app.post("/notes")
async def create_note(note: dict):
    print(f"[ROUTE] Running create_note() with payload: {note}")
    return {
        "message": "Note received successfully",
        "note": note,
    }