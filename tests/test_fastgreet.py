from fastgreet import greet, farewell


def test_greet():
    msg = greet("Bob")
    assert "Hello, Bob!" in msg


def test_farewell():
    msg = farewell("Sarah")
    assert "Goodbye, Sarah!" in msg
