from datetime import datetime

def add_numbers(x, y):
    """Adds two numbers and returns the result."""
    return x + y

def get_current_time():
    """Returns the current date and time as a string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
