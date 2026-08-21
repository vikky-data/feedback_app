from fastapi import FastAPI, Request
from app.router.task_route import router
import time

app = FastAPI()


@app.middleware("http")
async def logging_middleware(request: Request, call_next):

    start_time = time.time()

    response = await call_next(request)

    end_time = time.time()

    process_time = end_time - start_time

    print(f"URL: {request.url}")
    print(f"Method: {request.method}")
    print(f"Status Code: {response.status_code}")
    print(f"Process Time: {process_time:.4f} seconds")

    return response


app.include_router(router)


@app.get("/")
def start():
    return {"message": "welcome"}

@app.get("/message")
def start():
    return {"message":"hello world"}