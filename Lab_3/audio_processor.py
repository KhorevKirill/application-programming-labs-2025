import numpy as np
import soundfile as sf
import os


def mix_audio_files(file1_path: str, file2_path: str, output_path: str) -> np.ndarray:
    """
    Смешивает два аудиофайла
    Возвращает смешанные данные и частоту дискретизации
    """
    
    if not os.path.exists(file1_path):
        raise FileNotFoundError(f"Файл не найден: {file1_path}")
    if not os.path.exists(file2_path):
        raise FileNotFoundError(f"Файл не найден: {file2_path}")
    
    data1, samplerate1 = sf.read(file1_path)
    data2, samplerate2 = sf.read(file2_path)
    
    # Используем частоту дискретизации первого файла
    samplerate = samplerate1

    max_length = max(len(data1), len(data2))
    
    # Создаем массивы одинаковой длины, дополняя нулями
    if len(data1) < max_length:
        padding_shape = (max_length - len(data1),) + data1.shape[1:]
        data1_padded = np.vstack([data1, np.zeros(padding_shape)])
    else:
        data1_padded = data1
        
    if len(data2) < max_length:
        padding_shape = (max_length - len(data2),) + data2.shape[1:]
        data2_padded = np.vstack([data2, np.zeros(padding_shape)])
    else:
        data2_padded = data2
    
    mixed_data = 0.5 * data1_padded + 0.5 * data2_padded
    

    max_val = np.max(np.abs(mixed_data))
    if max_val > 1.0:
        mixed_data = mixed_data / max_val

    sf.write(output_path, mixed_data, samplerate)
    
    return data1_padded, data2_padded, mixed_data, samplerate


def load_audio_files(file1_path: str, file2_path: str):
    """
    Загружает два аудиофайла и возвращает их данные
    """
    if not os.path.exists(file1_path):
        raise FileNotFoundError(f"Файл не найден: {file1_path}")
    if not os.path.exists(file2_path):
        raise FileNotFoundError(f"Файл не найден: {file2_path}")
    
    data1, samplerate1 = sf.read(file1_path)
    data2, samplerate2 = sf.read(file2_path)
    
    return data1, data2, samplerate1, samplerate2