# Solar Solution Provider Website (Django)

A starter business website with:
- Home, About, Services, Products and Contact pages
- Customer enquiry form saved to the database
- Admin dashboard for managing enquiries and products
- Simple solar capacity/cost estimator (illustrative estimate only)

## Run locally

1. Install Python 3.10+.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:

   Windows:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create database tables:
   ```bash
   python manage.py migrate
   ```
6. Create an admin account:
   ```bash
   python manage.py createsuperuser
   ```
7. Start the website:
   ```bash
   python manage.py runserver
   ```

Open http://127.0.0.1:8000/ for the website and
http://127.0.0.1:8000/admin/ for the admin panel.

## Before publishing

- Replace the sample company name, phone, email and address in `core/templates/core/base.html`.
- Add real product information and verified pricing in the admin panel.
- Configure `DEBUG=False`, a strong `SECRET_KEY`, `ALLOWED_HOSTS`, HTTPS and a production database.
- Add privacy/terms pages and spam protection to the enquiry form.
- Solar estimator values are rough examples, not a formal engineering quote. Have a qualified installer verify system sizing and costs.
