import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd, inputValidator, buyValidator

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""

    return apology("TODO")


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.methods == 'GET':
        return render_template("buy.html")
    buyDTO = buyValidator(request)
    if type(buyDTO) == str:
        return apology(buyDTO)
    
    pass


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    return apology("TODO")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    if request.method == 'GET':
        return render_template("quote.html")
    if not request.form["symbol"]:
        return apology("INVALID STOCK")
    stock_data = lookup(request.form["symbol"])
    if not stock_data:
        return apology("INVALID STOCK")
    price = usd(stock_data["price"])
    return render_template("quoted.html", stock=stock_data, price=price)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == 'GET':
        return render_template("register.html")
    registerDTO = {"username": request.form.get('username'), "pwd": request.form.get(
        'password'), "again_pwd": request.form.get('password2')}
    error_msg = inputValidator(db, registerDTO)
    if error_msg:
        return apology(error_msg)
    error_msg = registerUser(registerDTO)
    if error_msg:
        return apology(error_msg, 500)
    return redirect("/")

def registerUser(DTO):
    hash = generate_password_hash(DTO["pwd"])
    db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                    DTO["username"], hash)
    rows = db.execute("SELECT * FROM users WHERE username = ?", DTO["username"])
    if len(rows) != 1:
        return "INTERNAL ERROR"
    session["user_id"] = rows[0]["id"]
    return None

@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    return apology("TODO")
