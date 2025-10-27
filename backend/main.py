from fastapi import Depends, FastAPI
from .models import Movie
from .database import session, engine
from . import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


database_models.Base.metadata.create_all(bind=engine)

def get_db():
    db=session()
    try:
      yield db
    finally: 
      db.close()


def init_db():
    db = session()
    count = db.query(database_models.Movie).count()
    if count == 0:
        initial_movies = [
            {"title": "Baahubali: The Beginning", "description": "Epic action film by S.S. Rajamouli", "watched": True},
            {"title": "Baahubali: The Conclusion", "description": "Epic finale of the saga", "watched": False},
            {"title": "Saaho", "description": "Action thriller with high-octane stunts", "watched": False}
        ]
        for m in initial_movies:
            db.add(database_models.Movie(**m))
        db.commit()
    db.close()

init_db()


@app.get("/")
def greet():
    return "Welcome to FastAPI Movie App "

@app.get("/movies")
def get_all_movies(db: Session =Depends(get_db)):
    db_movie=db.query(database_models.Movie).all()
    return  db_movie


@app.get("/movie/{id}")
def get_movie_by_id(id: int, db: Session =Depends(get_db)):
    db_movie=db.query(database_models.Movie).filter(database_models.Movie.id==id).first()
    if db_movie:
           return db_movie
    return "Movie not found"


@app.post("/movie")
def add_movie(movie: Movie, db: Session =Depends(get_db)):
    db.add(database_models.Movie(**movie.model_dump()))
    db.commit()   
    return movie
    

@app.put("/movie")
def update_movie(id: int, movie: Movie,  db: Session =Depends(get_db)):
    db_movie=db.query(database_models.Movie).filter(database_models.Movie.id==id).first()
    if db_movie:
        db_movie.title = movie.title
        db_movie.description = movie.description
        db_movie.watched = movie.watched
        db.commit()
        return "Movie updated"
    else:    
        return "No movie found"


@app.delete("/movie")
def delete_movie(id: int, db: Session =Depends(get_db)):
    db_movie=db.query(database_models.Movie).filter(database_models.Movie.id==id).first()
    if db_movie:
        db.delete(db_movie)
        db.commit()
        return "Movie deleted"
    else:
        return "Movie not found"
