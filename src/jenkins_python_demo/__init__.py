
__version__ = "1.0.0"


def greet(name: str) -> str:
    """Return a greeting."""
    cleaned_name = name.strip()

    if not cleaned_name:
        raise ValueError("Name cannot be empty")

    return f"Hello, {cleaned_name}! Welcome to Python Jenkins."


def add(first: int, second: int) -> int:
    """Add two numbers."""
    return first + second
