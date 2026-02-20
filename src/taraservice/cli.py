import argparse
import sys
import json
from pathlib import Path
from .io_local import read_file, write_json

def main():
    parser = argparse.ArgumentParser(description="Ingest local data files")
    parser.add_argument('--in', dest='input_file', required=True,
                       help='Path to input file (.json, .csv, or .txt)')
    parser.add_argument('--out', dest='output_file', required=True,
                       help='Path to output JSON file')
    parser.add_argument('--encoding', default='utf-8',
                       help='File encoding (default: utf-8)')
    
    args = parser.parse_args()
    
    try:
        input_path = Path(args.input_file)
        output_path = Path(args.output_file)
        
        # Читаем файл
        data = read_file(input_path, encoding=args.encoding)
        
        # Записываем результат
        write_json(data, output_path)
        
        print(f"✅ Файл успешно обработан и сохранён в {output_path}")
        
    except FileNotFoundError as e:
        print(f"❌ Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Ошибка формата JSON: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"❌ Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ Непредвиденная ошибка: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()