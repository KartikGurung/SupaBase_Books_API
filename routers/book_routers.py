from fastapi import APIRouter, HTTPException, status
from database import supabase
from models.book_models import (
    BookCreate, BookPatch, BookUpdate, BookResponse, BookActionResponse)

router = APIRouter(
    prefix='/books',
    tags=["Books"]
)


@router.get("", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def get_books():
    try:
        response = (supabase.table("books").select("*").execute())

    except Exception as error:
        print("GET request error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to retrieve Books")
    return response.data


@router.get('/{book_id}', response_model=BookResponse, status_code=status.HTTP_200_OK)
def get_book_by_id(book_id: int):
    try:
        response = (supabase.table("books").select("*").eq("id", book_id).single().execute())

    except Exception as error:
        print("GET/books/book_id error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to retrieve Book")
    
    if not response.data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")
    return response.data
