from fastapi import FastAPI

app = FastAPI(
    title="NextGen Bank API",
    description="A Fully functional next gen API with FastAPI"
)

@app.get('/')
def home():
    return {
        "message" : "Welcome to the API"
    }