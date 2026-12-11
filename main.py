def greet(name):
    """Return a greeting message."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name must be a non-empty string.")
    return f"Hello, {name.strip()}!"

if __name__ == "__main__":
    print(greet("World"))
