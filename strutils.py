import re


def slugify(text):
    """Convert text into a URL-friendly slug."""
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def truncate(text, length, suffix="..."):
    """Shorten text to at most `length` characters, adding a suffix if truncated."""
    if len(text) <= length:
        return text
    return text[: max(0, length - len(suffix))] + suffix


def is_palindrome(text):
    """Check whether text reads the same forwards and backwards, ignoring case and spaces."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]
