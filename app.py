from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(10))      # income / expense
    category = db.Column(db.String(50))
    amount = db.Column(db.Float)
    date = db.Column(db.String(20))

# Home page: show all transactions
@app.route("/")
def home():
    transactions = Transaction.query.all()
    return render_template("index.html", transactions=transactions)

# Add new transaction
@app.route("/add", methods=["POST"])
def add():
    txn = Transaction(
        type=request.form['type'],
        category=request.form['category'],
        amount=float(request.form['amount']),
        date=request.form.get('date', '2025-09-07')
    )
    db.session.add(txn)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    # Create tables inside app context
    with app.app_context():
        db.create_all()  # creates database tables if they don't exist
    app.run(debug=True)