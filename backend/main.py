from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import books, movies

app = FastAPI()

# Creating the coonection for frontend and backend with CORS
# Frontend can read backend API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #This is not used in bigger projects. * sign allows eanyone from internet to read the API
    allow_methods=["*"],
    allow_headers=["*"]
)

#Importing books and movie api files
app.include_router(books.router)
app.include_router(movies.router)

#Fake database
fake_db = [
    {"id": 1, "title": "Fällan", "media_type": "bok", "rating":3},
    {"id": 2, "title": "Eldvittnet", "media_type": "bok", "rating":3},
    {"id": 3, "title": "Hajen", "media_type": "film", "rating":5},
    {"id": 4, "title": "Krampus", "media_type": "film", "rating":2}
]

@app.get("/")
def read_root():
    return {"message": "Välkommen till BookNFilm API databas"}

@app.get("/items")
def get_items():
    return fake_db


