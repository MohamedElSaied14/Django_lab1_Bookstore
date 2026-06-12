from django.shortcuts import render, redirect
from django.http import Http404
from . import storage
from .forms import BookForm


def book_list(request):
    return render(request, "books/book_list.html", {"books": storage.get_all_books()})


def book_detail(request, book_id):
    book = storage.get_book(book_id)
    if book is None:
        raise Http404("Book not found")
    return render(request, "books/book_detail.html", {"book": book})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            storage.add_book(cd["title"], cd["author"], cd["price"])
            return redirect("book_list")
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "action": "Create"})


def book_edit(request, book_id):
    book = storage.get_book(book_id)
    if book is None:
        raise Http404("Book not found")
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            storage.update_book(book_id, cd["title"], cd["author"], cd["price"])
            return redirect("book_detail", book_id=book_id)
    else:
        form = BookForm(initial=book)
    return render(request, "books/book_form.html", {"form": form, "action": "Edit"})


def book_delete(request, book_id):
    book = storage.get_book(book_id)
    if book is None:
        raise Http404("Book not found")
    if request.method == "POST":
        storage.delete_book(book_id)
        return redirect("book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})
