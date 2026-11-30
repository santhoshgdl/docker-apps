from fastapi import FastAPI

app = FastAPI(
        title="hit API", 
        description="This is a simple API that returns a greeting message.", 
        version="1.0.0")


@app.get("/")
def root():
    # comment added for testing layer caching
    return {"message": "Hello, from inside the container!"}


@app.get("/health")
def health():
    return {"status": "ok"}