from pathlib import Path
import json
import csv
from datetime import datetime
from typing import Dict, Any

def read_file(file_path: Path, encoding: str = 'utf-8') -> Dict[str, Any]:
    """Читает файл и возвращает структуру с метаданными"""
    if not file_path.exists():
        raise FileNotFoundError(f"Файл {file_path} не найден")
    
    # Определяем формат по расширению
    suffix = file_path.suffix.lower()
    
    # Читаем содержимое в зависимости от формата
    if suffix == '.json':
        with open(file_path, 'r', encoding=encoding) as f:
            payload = json.load(f)
    elif suffix == '.csv':
        with open(file_path, 'r', encoding=encoding) as f:
            reader = csv.DictReader(f)
            payload = list(reader)
    elif suffix == '.txt':
        with open(file_path, 'r', encoding=encoding) as f:
            payload = f.read()
    else:
        raise ValueError(f"Неподдерживаемый формат файла: {suffix}")
    
    # Создаем структуру с метаданными
    result = {
        "source": {
            "type": "file",
            "path": str(file_path.absolute())
        },
        "loaded_at": datetime.now().isoformat(),
        "payload": payload
    }
    
    return result

def write_json(data: Dict[str, Any], output_path: Path):
    """Записывает данные в JSON файл"""
    # Создаем директории, если их нет
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)