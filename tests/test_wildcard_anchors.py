import re

from sigma.types import SigmaString

from militiacelestial.pcre import sigma_string_to_pcre2


def test_suffix_match():
    pattern = sigma_string_to_pcre2(SigmaString("*example.txt"))
    assert re.search(pattern, "my-example.txt")
    assert not re.search(pattern, "example.txt.bak")


def test_prefix_match():
    pattern = sigma_string_to_pcre2(SigmaString("example*"))
    assert re.search(pattern, "example.txt")
    assert not re.search(pattern, "my-example.txt")


def test_contains_match():
    pattern = sigma_string_to_pcre2(SigmaString("*example*"))
    assert re.search(pattern, "my-example.txt")
    assert not re.search(pattern, "document.txt")
