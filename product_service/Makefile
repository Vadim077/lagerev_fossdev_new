PORT ?= 8001

install:
	poetry install

run:
	poetry run uvicorn src.app.main:app --host 127.0.0.1 --port $(PORT) --reload

test:
	poetry run pytest