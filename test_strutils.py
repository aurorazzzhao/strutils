from strutils import slugify, truncate


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("  Café & Bar!!  ") == "caf-bar"


def test_truncate_shorter_than_limit():
    assert truncate("hello", 10) == "hello"


def test_truncate_longer_than_limit():
    assert truncate("hello world", 8) == "hello..."
