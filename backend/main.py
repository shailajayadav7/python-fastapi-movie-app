from fastapi import FastAPI, HTTPException, status
from .models import MovieCreate, MovieUpdate, MovieRead
from fastapi.middleware.cors import CORSMiddleware
from .database import supabase

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def greet():
    return "Welcome to FastAPI Movie App "

@app.get("/movies", response_model=list[MovieRead])
def get_all_movies():
    response = supabase.table("movies").select("*").execute()
    if not response.data:
        return []
    return response.data


@app.get("/movies/{id}", response_model=MovieRead)
def get_movie_by_id(id: int):
    response = supabase.table("movies").select("*").eq("id", id).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Movie not found")
    return response.data[0]


@app.post("/movies", response_model=MovieRead, status_code=status.HTTP_201_CREATED)
def create_movie(movie: MovieCreate):
    response = supabase.table("movies").insert({
        "title": movie.title,
        "description": movie.description,
        "watched": movie.watched
    }).execute()

    if response.data:
        return response.data[0]
    raise HTTPException(status_code=400, detail="Failed to insert movie")




@app.put("/movies/{id}", response_model=MovieRead)
def update_movie(id: int, movie: MovieUpdate):
    existing = supabase.table("movies").select("*").eq("id", id).execute()
    if not existing.data:
        raise HTTPException(status_code=404, detail="Movie not found")

    response = supabase.table("movies").update({
        "title": movie.title,
        "description": movie.description,
        "watched": movie.watched
    }).eq("id", id).execute()

    if response.data:
        return response.data[0]
    raise HTTPException(status_code=400, detail="Failed to update movie")


@app.delete("/movies/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(id: int):
    existing = supabase.table("movies").select("id").eq("id", id).execute()
    if not existing.data:
        raise HTTPException(status_code=404, detail="Movie not found")

    supabase.table("movies").delete().eq("id", id).execute()
    return {"message": "Movie deleted successfully"}

