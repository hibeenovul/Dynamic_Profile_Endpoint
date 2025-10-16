Profile API

A simple public API built with **Django REST Framework** that returns JSON data including user information, a timestamp, and a random fact.  
This project is designed to demonstrate REST API development, deployment, and documentation skills.

---

Features

- Public API endpoint (`/me/`) that returns:
  - Your registered **email**
  - Your **name**
  - Your **tech stack**
  - Current **timestamp** in ISO 8601 format
  - A random **fun fact**
- CORS enabled for cross-origin access
- Uses **Django REST Framework** + **CORS Headers**
- Ready for deployment on platforms like **Render**, **Railway**, or **Vercel (via API Gateway)**

---

 Tech Stack

- **Python** 3.12+
- **Django** 5.2
- **Django REST Framework**
- **django-cors-headers**
- **python-dotenv**
- **Whitenoise** (for static files in production)

---

 Installation & Setup

1 Clone the repository
```bash
git clone git@github.com:hibeenovul/HNG13.git
cd HNG13
cd BACKEND_WIZARDS_STAGE0
cd profile_api

2 Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows

3 Install dependencies
pip install -r requirements.txt

4 Create a .env file in the project root (outside manage.py)
SECRET_KEY=your-secret-key
DEBUG=True

5 Apply migrations and run the server
python manage.py migrate
python manage.py runserver

 Author
Ibrahim Adeyemi Ogunleke
📧 hibeenovul19@gmail.com
