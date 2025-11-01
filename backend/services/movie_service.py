from fastapi import HTTPException, status
from backend.repositories import movie_repository

def list_movies():
    return movie_repository.get_all_movies()

def get_movie(movie_id: int):
    movie = movie_repository.get_movie_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return movie

def create_movie(movie_data):
    movie = movie_repository.insert_movie(movie_data)
    if not movie:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to create movie")
    return movie

def update_movie(movie_id: int, movie_data):
    existing = movie_repository.get_movie_by_id(movie_id)
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    movie = movie_repository.update_movie(movie_id, movie_data)
    if not movie:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to update movie")
    return movie

def delete_movie(movie_id: int):
    existing = movie_repository.get_movie_by_id(movie_id)
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    movie_repository.delete_movie(movie_id)
    return {"message": "Movie deleted successfully"}
