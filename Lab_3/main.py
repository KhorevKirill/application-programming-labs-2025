import argparse
import os
from audio_processor import mix_audio_files
from visualization import visualize_audio


def parse_args():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(description='Смешивание двух аудиофайлов с коэффициентом 0.5')
    parser.add_argument('--file1', required=True, help='Путь к первому аудиофайлу')
    parser.add_argument('--file2', required=True, help='Путь ко второму аудиофайлу')
    parser.add_argument('--output', required=True, help='Путь для сохранения результата')
    
    return parser.parse_args()


def main():
    """Основная функция"""
    try:
        args = parse_args()
        
        os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else '.', 
                   exist_ok=True)
        
        data1, data2, mixed_data, samplerate = mix_audio_files(args.file1, args.file2, args.output)
        
        print(f"Размер получившегося файла: {mixed_data.shape}")
        print(f"Результат сохранен в: {args.output}")
        
        # Визуализация с помощью matplotlib
        visualize_audio(data1, data2, mixed_data, samplerate)
        
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()