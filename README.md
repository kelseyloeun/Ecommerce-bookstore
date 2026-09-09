# Ecommerce Bookstore project Description

The Ecommerce Bookstore is a web application built using Django, Python, PostgreSQL, HTML, and CSS.

The purpose of this project is to allow users to search for books, view book information, add books to a shopping cart, place an order, and receive an email containing a placeholder file for an eBook.

## Features

- Browse available books
- Search for books by title or author
- View book details
- Support books with multiple authors
- Add books to a shopping cart
- Remove books from the shopping cart
- Calculate the order total
- Enter customer information during checkout
- Create and store customer orders
- Display an order confirmation page
- Send an order confirmation email
- Attach a placeholder eBook file to the email
- Professional website styling using CSS

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML
- CSS
- SQL
- SMTP Email

## Database

The project uses a PostgreSQL relational database.

The main database tables are:

- `customer`
- `book`
- `author`
- `book_author`
- `orders`
- `order_item`

Books and authors have a many-to-many relationship.

The `book_author` table is an associative table that connects the `book` and `author` tables.

This allows:

- One book to have multiple authors
- One author to have multiple books

## Shopping Cart

Users can add books to their shopping cart.

The shopping cart displays:

- Book title
- Author(s)
- Price
- Order total

## Checkout

During checkout, the customer enters:

- Name
- Email address

When the customer places an order, and the application then:

1. Creates or retrieves the customer.
2. Creates an order.
3. Creates the associated order items.
4. Calculates and stores the order total.
5. Sends the customer a confirmation email.
6. Clears the shopping cart.
7. Displays an order confirmation page.

## Email System

The application uses Django's email system and apple SMTP to send order emails.

After an order is placed, the customer receives an email containing a `.txt` file that acts as a placeholder for the purchased eBook.


## Email Security

Email credentials are stored using environment variables rather than directly inside the source code.

Passwords and app-specific passwords should not uploaded to GitHub.

They are replaced with "YourPasswordHere"

## Running the Project

Navigate to the project directory:

    cd ecommerce

Activate the virtual environment:

    source venv/bin/activate

Make sure the required environment variables are configured.

Because your bookstore sends emails through iCloud, you'll need to set the two environment variables if you want checkout/email delivery to work:

    export BOOKSTORE_EMAIL="your_icloud_email"
    export BOOKSTORE_EMAIL_PASSWORD="your_app_specific_password"

Then start the Django development server:

    python3 manage.py runserver

Open the website in a browser at:

    http://127.0.0.1:8000/

## Future Improvements

Possible improvements include:

- User accounts and login
- Book cover images
- Book categories
- Order history
- Payment processing
- Deployment to a public web server

## Author

Kelsey Loeun
