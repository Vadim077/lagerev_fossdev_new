VENV = .venv
PYTHON = $(VENV)/Scripts/python
PIP = $(VENV)/Scripts/pip
MYPY = $(VENV)/Scripts/mypy
BLACK = $(VENV)/Scripts/black

.PHONY: setup run typecheck format check-requirements check clean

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

# Запустит всё одной командой
check: format typecheck check-requirements

# Команда для полной очистки проекта
clean:
	rm -rf $(VENV)
	rm -rf .mypy_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +