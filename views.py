from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.utils import timezone
from django.core.mail import EmailMessage

from .models import Book, Customer, Order, OrderItem


# Display all books and allow the user to search
def book_list(request):
    query = request.GET.get("q")

    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) |
            Q(authors__name__icontains=query)
        ).distinct()
    else:
        books = Book.objects.all()

    return render(
        request,
        "store/book_list.html",
        {
            "books": books,
            "query": query
        }
    )


# Display information about one book
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    return render(
        request,
        "store/book_detail.html",
        {
            "book": book
        }
    )


# Add a book to the shopping cart
def add_to_cart(request, book_id):
    cart = request.session.get("cart", [])

    # Only add the book if it is not already in the cart
    if book_id not in cart:
        cart.append(book_id)

    request.session["cart"] = cart

    return redirect("cart")


# Display the shopping cart
def cart_view(request):
    cart = request.session.get("cart", [])

    books = Book.objects.filter(id__in=cart)

    total = sum(book.price for book in books)

    return render(
        request,
        "store/cart.html",
        {
            "books": books,
            "total": total
        }
    )


# Remove a book from the shopping cart
def remove_from_cart(request, book_id):
    cart = request.session.get("cart", [])

    if book_id in cart:
        cart.remove(book_id)

    request.session["cart"] = cart

    return redirect("cart")


# Display checkout and process the order
def checkout(request):
    # Get the shopping cart
    cart = request.session.get("cart", [])

    # Get the books in the cart
    books = Book.objects.filter(id__in=cart)

    # Calculate the total price
    total = sum(book.price for book in books)

    # Run this section when the customer clicks Place Order
    if request.method == "POST":

        # Get customer information from checkout.html
        name = request.POST.get("name")
        email = request.POST.get("email")

        # Find an existing customer or create a new one
        customer, created = Customer.objects.get_or_create(
            email=email,
            defaults={
                "name": name,
                "created_at": timezone.now()
            }
        )

        # Create the order
        order = Order.objects.create(
            customer=customer,
            order_date=timezone.now(),
            total_price=total
        )

        # Create an OrderItem for each book
        for book in books:
            OrderItem.objects.create(
                order=order,
                book=book,
                quantity=1,
                price=book.price
            )

        # Create the confirmation email
        email_message = EmailMessage(
            subject=f"Bookstore Order #{order.id}",
            body=(
                "Thank you for your order.\n\n"
                "Your eBook placeholder files are attached."
            ),
            from_email=None,
            to=[customer.email],
        )

        # Create a placeholder eBook file for each purchased book
        for book in books:

            # Get the author name or names
            author_names = ", ".join(
                author.name for author in book.authors.all()
            )

            # Text that will go inside the placeholder file
            content = (
                f"{book.title}\n"
                f"Author: {author_names}\n\n"
                "This file is a placeholder for the eBook."
            )

            # Name of the attached file
            filename = f"{book.title}_ebook.txt"

            # Attach the placeholder file to the email
            email_message.attach(
                filename,
                content,
                "text/plain"
            )

        # Send the email
        email_message.send()

        # Empty the shopping cart after the order is completed
        request.session["cart"] = []

        # Display the confirmation page
        return render(
            request,
            "store/order_confirmation.html",
            {
                "order": order,
                "customer": customer
            }
        )

    # Display checkout.html before the order is submitted
    return render(
        request,
        "store/checkout.html",
        {
            "books": books,
            "total": total
        }
    )