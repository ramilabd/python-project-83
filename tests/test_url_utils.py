import pytest

from page_analyzer.url_utils import normalize_url, validate_url


@pytest.mark.parametrize(
    ('raw_url', 'expected'),
    [
        ('https://example.com', 'https://example.com'),
        ('HTTPS://Example.COM', 'https://example.com'),
        ('https://example.com/path?page=1', 'https://example.com'),
        ('https://user:pw@example.com', 'https://example.com'),
        ('http://example.com:8080/path', 'http://example.com:8080'),
    ],
)
def test_normalize_url(raw_url, expected):
    assert normalize_url(raw_url) == expected


@pytest.mark.parametrize(
    'url',
    ['http://example.com', 'https://example.com/path'],
)
def test_validate_url_accepts_correct_url(url):
    assert validate_url(url) == {}


@pytest.mark.parametrize(
    ('url', 'message'),
    [
        ('', 'URL обязателен'),
        ('https://example.com/' + 'a' * 250, 'URL превышает 255 символов'),
        ('example.com', 'Некорректный URL'),
        ('ftp://example.com', 'Некорректный URL'),
    ],
)
def test_validate_url_rejects_wrong_url(url, message):
    assert validate_url(url) == {'url': message}
