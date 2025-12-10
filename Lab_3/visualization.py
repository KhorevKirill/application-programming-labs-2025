import matplotlib.pyplot as plt
import numpy as np


def visualize_audio(original1: np.ndarray, original2: np.ndarray, mixed: np.ndarray, samplerate: int) -> None:
    """
    Создает графики исходных аудиофайлов и результаты смешивания
    """
    
    time1 = np.arange(len(original1)) / samplerate
    time2 = np.arange(len(original2)) / samplerate  
    time_mixed = np.arange(len(mixed)) / samplerate
    

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))
    
    # Первый файл
    ax1.plot(time1, original1)
    ax1.set_title('Исходный аудиофайл 1')
    ax1.set_ylabel('Амплитуда')
    ax1.grid(True)
    ax1.set_xlim(0, max(time1[-1], time2[-1], time_mixed[-1]))
    
    # Второй файл  
    ax2.plot(time2, original2)
    ax2.set_title('Исходный аудиофайл 2')
    ax2.set_ylabel('Амплитуда')
    ax2.grid(True)
    ax2.set_xlim(0, max(time1[-1], time2[-1], time_mixed[-1]))
    
    # Результат
    ax3.plot(time_mixed, mixed)
    ax3.set_title('Результат смешивания (коэффициент 0.5)')
    ax3.set_xlabel('Время (сек)')
    ax3.set_ylabel('Амплитуда')
    ax3.grid(True)
    ax3.set_xlim(0, max(time1[-1], time2[-1], time_mixed[-1]))
    
    plt.tight_layout()#Выравнивание графиков
    plt.show()#Вывод