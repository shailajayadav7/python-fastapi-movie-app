from fastapi import Depends, FastAPI, HTTPException, status
from .models import MovieCreate, MovieUpdate, MovieRead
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

@app.get("/movies", response_model=list[MovieRead])
def get_all_movies(db: Session = Depends(get_db)):
    return db.query(database_models.Movie).all()


@app.get("/movies/{id}", response_model=MovieRead)
def get_movie_by_id(id: int, db: Session = Depends(get_db)):
    movie = db.query(database_models.Movie).filter(database_models.Movie.id == id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@app.post("/movies", response_model=MovieRead, status_code=status.HTTP_201_CREATED)
def create_movie(movie: MovieCreate, db: Session = Depends(get_db)):
    existing_movie = db.query(database_models.Movie).filter(
        database_models.Movie.title == movie.title
    ).first()

    if existing_movie:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Movie with this title already exists"
        )
    db_movie = database_models.Movie(**movie.model_dump())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie



    

@app.put("/movies/{id}", response_model=MovieRead)
def update_movie(id: int, movie: MovieUpdate, db: Session = Depends(get_db)):
    db_movie = db.query(database_models.Movie).filter(database_models.Movie.id == id).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    if movie.title:
        existing_movie = db.query(database_models.Movie).filter(
            database_models.Movie.title == movie.title,
            database_models.Movie.id != id
        ).first()
        if existing_movie:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Another movie with this title already exists"
            )

    for key, value in movie.model_dump(exclude_unset=True).items():
        setattr(db_movie, key, value)

    db.commit()
    db.refresh(db_movie)
    return db_movie


@app.delete("/movies/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(id: int, db: Session = Depends(get_db)):
    db_movie = db.query(database_models.Movie).filter(database_models.Movie.id == id).first()
    if not db_movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    db.delete(db_movie)
    db.commit()

