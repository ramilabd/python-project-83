.PHONY: install setup dev lint start build-css build render-start test

install:
	uv sync
	npm install

setup: build
	psql -a -d $(DATABASE_URL) -f database.sql

dev:
	uv run flask --debug --app page_analyzer:app run

test:
	uv run pytest

lint:
	uv run ruff check page_analyzer tests

PORT ?= 8000
start:
	uv run gunicorn -w 5 -b 0.0.0.0:$(PORT) page_analyzer:app

build-css:
	npm run build:css

build: install build-css

render-start:
	gunicorn -w 5 -b 0.0.0.0:$(PORT) page_analyzer:app