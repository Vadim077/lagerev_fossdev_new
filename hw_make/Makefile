VENV = .venv
PYTHON = $(VENV)/Scripts/python
PIP = $(VENV)/Scripts/pip

.PHONY: setup run

setup:
	python -m venv $(VENV)
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) src/app.py