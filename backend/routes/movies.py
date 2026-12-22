from fastapi import APIRouter
import httpx
from dotenv import load_dotenv
import os

load_dotenv()
router = APIRouter();

OMDB_API_KEY = os.getenv("OMDB_API_KEY")

@router.get("/search/movies")
async def search_movies(query: str):
    host = "omdbapi.com"
    url = f"https://{host}/?apikey={OMDB_API_KEY}&s={query}&type=movie"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
        print("hämtad data", data) #Erase later after testing

        fetched_movies = []
        for movie in data.get("Search", [])[:5]:
            poster = movie.get("Poster")
            cover_url = poster if poster and poster != "N/A" else None

            fetched_movies.append({
                "title": movie.get("Title"),
                "director": "IMDb-film",
                "year": movie.get("Year"),
                "cover_url": cover_url,
                "media_type": "film"
            })

        return fetched_movies