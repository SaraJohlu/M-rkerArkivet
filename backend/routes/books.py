from fastapi import APIRouter
import httpx
router = APIRouter()

# Fetching open Library API as a new endpoint.
@router.get("/search/books")
async def search_books(query: str):
    base_url = "https://openlibrary.org"
    url = f"{base_url}/search.json?q={query}&limit=5"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()

    fetched_books = []
    for book in data.get("docs", []):
        cover_id = book.get("cover_i")
        cover_url = f"https://openlibrary.org{cover_id}-M.jpg" if cover_id else None

        fetched_books.append({
            "title": book.get("title"),
            "author": book.get("author_name", ["Okänd författare"])[0],
            "year": book.get("first_publish_year"),
            "cover_url": cover_url,
            "media_type": "bok"
        })
    return fetched_books