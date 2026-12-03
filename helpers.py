import requests

from flask import redirect, render_template, session
from functools import wraps

def apology(message, code=400):
    """Render message as an apology to user."""

    def escape(s):
        """
        Escape special characters.

        https://github.com/jacebrowning/memegen#special-characters
        """
        for old, new in [
            ("-", "--"),
            (" ", "-"),
            ("_", "__"),
            ("?", "~q"),
            ("%", "~p"),
            ("#", "~h"),
            ("/", "~s"),
            ('"', "''"),
        ]:
            s = s.replace(old, new)
        return s

    return render_template("apology.html", top=code, bottom=escape(message)), code


def login_required(f):
    """
    Decorate routes to require login.

    https://flask.palletsprojects.com/en/latest/patterns/viewdecorators/
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function


def lookup(symbol):
    """Look up quote for symbol."""
    url = f"https://finance.cs50.io/quote?symbol={symbol.upper()}"
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for HTTP error responses
        quote_data = response.json()
        return {
            "name": quote_data["companyName"],
            "price": quote_data["latestPrice"],
            "symbol": symbol.upper()
        }
    except requests.RequestException as e:
        print(f"Request error: {e}")
    except (KeyError, ValueError) as e:
        print(f"Data parsing error: {e}")
    return None


def usd(value):
    """Format value as USD."""
    return f"${value:,.2f}"

def inputValidator(userDB, registerDTO):
    if not registerDTO["username"]:
        return "USERNAME CANNOT BE EMPTY"
    row = userDB.execute("SELECT * FROM users WHERE username = ?", registerDTO["username"])
    if len(row) != 0:
        return "USERNAME ALREADY TAKEN"
    if not registerDTO["pwd"]:
        return "PASSWORD CANNOT BE EMPTY"
    if not registerDTO["again_pwd"]:
        return "CONFIRM PASSWORD CANNOT BE EMPTY"
    if registerDTO["again_pwd"] != registerDTO["pwd"]:
        return "PASSWORD AND CONFIRM PASSWORD DOES NOT MATCH"
    return None

def buyValidator(request)
    if not request.form["symbol"]:
        return "INVALID SYMBOL"
    stock = lookup(request.form["symbol"])
    if not stock:
        return "INVALID SYMBOL"
    if not request.form['shares'] or not request.form['shares'].isdigit():
        return "INVALID SHARES"
    shares = int(request.form['shares'])
    if shares < 1:
        return "INVALID SHARES"
    buyDTO = {'symbol' : stock['symbol'], 'price' : stock['price'], 'shares' : shares}
    return buyDTO
