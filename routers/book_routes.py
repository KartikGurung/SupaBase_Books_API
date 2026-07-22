from fastapi import APIRouter, HTTPException, status
from database import supabase
from models.book_models import (
    BookCreate, BookPatch, BookUpdate, BookResponse, BookActionResponse)

from dependencies import CurrentAdmin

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
        response = (supabase.table("books").select(
            "*").eq("id", book_id).execute())

    except Exception as error:
        print("GET/books/book_id error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to retrieve Book")

    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")
    return response.data[0]


@router.post('', response_model=BookActionResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, current_adim: CurrentAdmin):
    book_data = book.model_dump()
    try:
        response = supabase.table("books").insert(
            book_data).select("*").execute()

    except Exception as error:
        print("POST request error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to create Book")

    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Book Not Created")
    return {
        "message": "Book created Sucessfully",
        "book": response.data[0]
    }


@router.put('/{book_id}', response_model=BookActionResponse, status_code=status.HTTP_200_OK)
def update_book(book_id: int, book: BookUpdate, current_admin: CurrentAdmin):
    update_book = book.model_dump()
    try:
        response = supabase.table("books").update(
            update_book).eq("id", book_id).select("*").execute()
    except Exception as error:
        print("Book update error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to update the book")

    if not response.data:
        raise HTTPException(status_code=404, detail="Book Not Found")

    return {
        "message": "Book Updated Sucessfully",
        "book": response.data[0]
    }


@router.patch('/{book_id}', response_model=BookActionResponse, status_code=status.HTTP_200_OK)
def patch_book(book_id: int, book: BookPatch, current_admin: CurrentAdmin):
    patch_book = book.model_dump(exclude_unset=True)

    if not patch_book:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="No fields provided for update")

    try:
        response = supabase.table("books").update(
            patch_book).eq("id", book_id).select("*").execute()

    except Exception as error:
        print("Book Patch error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Book Not Patched")

    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return {
        "message": "Book Patched Sucessfully",
        "book": response.data[0]
    }


@router.delete('/{book_id}', response_model=BookActionResponse, status_code=status.HTTP_200_OK)
def delete_book(book_id: int, current_admin: CurrentAdmin):
    try:
        response = supabase.table("books").delete().eq(
            "id", book_id).select("*").execute()

    except Exception as error:
        print("Error in deleting the book:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to delete the book")

    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")
    return {
        "message": "Book Deleted Sucessfully",
        "book": response.data[0]
    }
