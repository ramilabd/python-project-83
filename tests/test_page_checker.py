from unittest.mock import Mock

from page_analyzer import page_checker

HTML = b'''
<html>
  <head>
    <title>Test title</title>
    <meta name="description" content=" Test description ">
  </head>
  <body><h1>Hi <b>big</b> world</h1></body>
</html>
'''


def test_check_url(monkeypatch):
    response = Mock(status_code=200, content=HTML)
    monkeypatch.setattr(
        page_checker.requests, 'get', Mock(return_value=response)
    )

    assert page_checker.check_url('https://example.com') == {
        'status_code': 200,
        'h1': 'Hi big world',
        'title': 'Test title',
        'description': 'Test description',
    }
