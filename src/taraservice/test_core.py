import pytest
import json
from pathlib import Path
from src.taraservice.io_local import read_file

def test_read_json_file(tmp_path):
    """Тест чтения корректного JSON файла"""
    # Создаем временный JSON файл
    test_data = {"name": "John", "age": 30, "city": "Moscow"}
    json_file = tmp_path / "test.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(test_data, f)
    
    # Тестируем чтение
    result = read_file(json_file)
    
    # Проверяем структуру результата
    assert "source" in result
    assert "loaded_at" in result
    assert "payload" in result
    assert result["payload"] == test_data
    assert result["source"]["type"] == "file"
    assert Path(result["source"]["path"]).exists()

def test_invalid_json(tmp_path):
    """Тест обработки невалидного JSON"""
    json_file = tmp_path / "invalid.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        f.write('{"name": "John", age: 30}')  # Невалидный JSON (ключ без кавычек)
    
    with pytest.raises(json.JSONDecodeError):
        read_file(json_file)

def test_file_not_found():
    """Тест обработки отсутствующего файла"""
    with pytest.raises(FileNotFoundError):
        read_file(Path("nonexistent_file.txt"))

def test_csv_file(tmp_path):
    """Тест чтения CSV файла"""
    # Создаем временный CSV файл
    csv_content = "name,age,city\nJohn,30,Moscow\nAnna,25,SPb"
    csv_file = tmp_path / "test.csv"
    with open(csv_file, 'w', encoding='utf-8') as f:
        f.write(csv_content)
    
    # Тестируем чтение
    result = read_file(csv_file)
    
    # Проверяем результат
    assert len(result["payload"]) == 2
    assert result["payload"][0]["name"] == "John"
    assert result["payload"][1]["city"] == "SPb"

def test_txt_file(tmp_path):
    """Тест чтения текстового файла"""
    # Создаем временный TXT файл
    txt_content = "Hello, World!"
    txt_file = tmp_path / "test.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(txt_content)
    
    # Тестируем чтение
    result = read_file(txt_file)
    
    # Проверяем результат
    assert result["payload"] == txt_content