import re
import sys
from pathlib import Path

req_file = Path('requirements.txt')
src_dir = Path('src')

# Читаем зависимости
with req_file.open(encoding='utf-8') as f:
    reqs = {line.split('==')[0].strip().lower() for line in f if line.strip() and not line.startswith('#')}

# Ищем все импорты в нашем коде
imports = set()
for py_file in src_dir.rglob('*.py'):
    content = py_file.read_text(encoding='utf-8')
    imports.update(re.findall(r'^import (\w+)', content, re.MULTILINE))
    imports.update(re.findall(r'^from (\w+)', content, re.MULTILINE))

# Игнорируем стандартные библиотеки Питона
stdlib = {'os', 'sys', 'math', 'time', 're', 'ast', 'pathlib'}
third_party_imports = imports - stdlib

# Проверяем, есть ли неучтенные пакеты
missing = third_party_imports - reqs
if missing:
    print(f"Найдены импорты, которых нет в requirements.txt: {missing}")
    sys.exit(1)
else:
    print("Все импорты указаны в зависимостях!")
    sys.exit(0)