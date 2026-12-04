from unittest.mock import MagicMock

import pytest
import requests

from page_analyzer import app, page_checker, repository

URL = {'id': 1, 'name': 'https://example.com', 'created_at': '2026-12-04'}


@pytest.fixture
def client():
    app.config.update(TESTING=True, SECRET_KEY='test')
    return app.test_client()


@pytest.fixture
def db(monkeypatch):
    connection = MagicMock()
    monkeypatch.setattr(
        repository, 'get_connection', MagicMock(return_value=connection)
    )
    cursor = connection.__enter__.return_value.cursor.return_value
    cur = cursor.__enter__.return_value
    cur.fetchall.return_value = []
    return cur


def test_index(client):
    assert client.get('/').status_code == 200


def test_urls_list(client, db):
    assert client.get('/urls').status_code == 200


def test_add_wrong_url(client):
    response = client.post('/urls', data={'url': 'abc'})
    assert response.status_code == 422


@pytest.mark.parametrize(
    'rows',
    [[None, (1,)], [URL]],
    ids=['new', 'existing'],
)
def test_add_url(client, db, rows):
    db.fetchone.side_effect = rows
    response = client.post('/urls', data={'url': URL['name']})
    assert response.location == '/urls/1'


def test_show_url(client, db):
    db.fetchone.return_value = URL
    assert client.get('/urls/1').status_code == 200


def test_show_missing_url(client, db):
    db.fetchone.return_value = None
    assert client.get('/urls/1').status_code == 404
    assert client.post('/urls/1/checks').status_code == 404


def test_create_check(client, db, monkeypatch):
    db.fetchone.side_effect = [URL, (1,)]
    data = {'status_code': 200, 'h1': '', 'title': '', 'description': ''}
    monkeypatch.setattr(page_checker, 'check_url', lambda url: data)
    assert client.post('/urls/1/checks').location == '/urls/1'


def test_create_check_error(client, db, monkeypatch):
    db.fetchone.return_value = URL
    error = MagicMock(side_effect=requests.RequestException)
    monkeypatch.setattr(page_checker, 'check_url', error)
    assert client.post('/urls/1/checks').location == '/urls/1'
