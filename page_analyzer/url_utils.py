from urllib.parse import urlparse

import validators


def normalize_url(url):
    parsed = urlparse(url)
    host = parsed.netloc.rsplit('@', 1)[-1]
    return f'{parsed.scheme}://{host}'.lower()


def validate_url(url):
    errors = {}
    if not url:
        errors['url'] = 'URL обязателен'
    elif len(url) > 255:
        errors['url'] = 'URL превышает 255 символов'
    elif (urlparse(url).scheme not in ('http', 'https')
        or not validators.url(url)):
        errors['url'] = 'Некорректный URL'
    return errors
