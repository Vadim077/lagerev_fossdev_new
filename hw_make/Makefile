VENV = .venv
PYTHON = $(VENV)/Scripts/python
PIP = $(VENV)/Scripts/pip
MYPY = $(VENV)/Scripts/mypy
BLACK = $(VENV)/Scripts/black

.PHONY: setup run typecheck format check-requirements

# Таргет для создания окружения и установки библиотек
setup:
	python -m venv $(VENV)
	$(PIP) install -r requirements.txt

# Таргет для запуска нашего приложения
run:
	$(PYTHON) src/app.py

# Проверка типов
typecheck:
	$(MYPY) src/

# Проверка и автоматическое форматирование кода
format:
	$(BLACK) src/

# Проверка зависимостей
check-requirements:
	$(PYTHON) scripts/check_deps.py