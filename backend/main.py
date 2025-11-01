from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes.movies import router as movie_router

app = FastAPI(title="Movie API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movie_router)

@app.get("/")
def greet():
    return {"message":"Welcome to FastAPI Movie App "}
