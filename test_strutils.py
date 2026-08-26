from strutils import slugify, truncate, is_palindrome


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("  Café & Bar!!  ") == "caf-bar"


def test_truncate_shorter_than_limit():
    assert truncate("hello", 10) == "hello"


def test_truncate_longer_than_limit():
    assert truncate("hello world", 8) == "hello..."


def test_is_palindrome_true():
    assert is_palindrome("A man a plan a canal Panama")


def test_is_palindrome_false():
    assert not is_palindrome("Hello World")
