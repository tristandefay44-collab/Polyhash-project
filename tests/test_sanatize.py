from src.sanatize import sanatize
from pytest import mark


@mark.parametrize(
    ("file", "excpeted"),
    [("test0.in", "0 1"), ("test1.in", "0 1"), ("test2.in", "0 1\n0 1")],
)
def test_sanatize(file: str, excpeted: str):
    assert sanatize(f"tests/assets/{file}") == excpeted
