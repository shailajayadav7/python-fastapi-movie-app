from fastapi import APIRouter
from backend.schemas.movie_schema import MovieCreate, MovieUpdate  
from backend.services import movie_service

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.get("/")
def get_movies():
    return movie_service.list_movies()

@router.get("/{movie_id}")
def get_movie(movie_id: int):
    return movie_service.get_movie(movie_id)

@router.post("/")
def create_movie(movie: MovieCreate):
    return movie_service.create_movie(movie.dict())

@router.put("/{movie_id}")
def update_movie(movie_id: int, movie: MovieUpdate):
    return movie_service.update_movie(movie_id, movie.dict(exclude_unset=True))

@router.delete("/{movie_id}")
def delete_movie(movie_id: int):
    return movie_service.delete_movie(movie_id)
