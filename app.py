import os

API_KEY = os.environ.get("API_KEY")


def greet(name):
    return f"hello {name}"
