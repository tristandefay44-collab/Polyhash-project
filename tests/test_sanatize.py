from src.sanatize import sanatize_line, sanatize_file
from pytest import mark


@mark.parametrize(
    ("file", "excepted"),
    [("test0.in", "0 1"), ("test1.in", "0 1"), ("test2.in", "0 1\n0 1")],
)
def test_sanatize_file(file: str, excepted: str):
    assert sanatize_file(f"tests/assets/{file}") == excepted


@mark.parametrize(
    ("line", "excepted"),
    [("0 1 # testing", "0 1"), ("0 1", "0 1")],
)
def test_sanatize_line(line: str, excepted: str):
    assert sanatize_line(line) == excepted
