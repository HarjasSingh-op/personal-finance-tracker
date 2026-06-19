# Personal Finance Tracker

A beginner-friendly **Flask-based web application** that helps users track income, expenses, and savings.  
It provides a simple dashboard interface for managing finances and visualizing spending habits.  

## ✨ Features
- Add and manage **income** and **expense** records.
- Store financial data in a **SQLite database (finance.db)**.
- Responsive **HTML/CSS templates** for dashboard and homepage.
- Categorize expenses and view total savings.
- User-friendly **web interface** powered by Flask.

## 🛠️ Technologies Used
- **Python 3**
- **Flask** (backend web framework)
- **SQLite** (database)
- **HTML, CSS** (frontend templates)
- **Jinja2** (templating engine)

## 📂 Project Structure
personal-finance-tracker/
│── app.py # Main Flask application

│── instance/

│ └── finance.db # SQLite database

│── static/

│ └── style.css # Styling for frontend

│── templates/

│ ├── dashboard.html # Finance dashboard

│ └── index.html # Homepage

│── README.md # Project documentation

## 🚀 Getting Started

1. Clone the repository:
   
   git clone https://github.com/HarjasSingh-op/personal-finance-tracker.git


2. Navigate to the project folder:

cd personal-finance-tracker
Create and activate a virtual environment:

3. Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

4. Install dependencies:

pip install flask

5. Run the Flask app:
python app.py

6. Open your browser and visit:

http://127.0.0.1:5000/
