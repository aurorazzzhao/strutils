# strutils

A tiny collection of pure Python string helpers.

## Functions

- `slugify(text)` — convert text into a URL-friendly slug.
- `truncate(text, length, suffix="...")` — shorten text to at most `length` characters.
- `is_palindrome(text)` — check whether text reads the same forwards and backwards, ignoring case and spaces.

## Usage

```python
from strutils import slugify, truncate, is_palindrome

slugify("Hello World")       # "hello-world"
truncate("hello world", 8)   # "hello..."
is_palindrome("A man a plan a canal Panama")  # True
```

## Tests

```bash
pytest
```
