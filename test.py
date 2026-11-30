"""Dummy test script for the Genai project."""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def test_greet():
    assert greet("World") == "Hello, World!"


if __name__ == "__main__":
    test_greet()
    print(greet("World"))
    print("All tests passed.")
