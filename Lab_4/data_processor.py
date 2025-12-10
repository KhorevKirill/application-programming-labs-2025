import numpy as np
import pandas as pd
import soundfile as sf

def load_csv(csv_path: str) -> pd.DataFrame:
    """
    Загружает CSV-файл. Возвращает DataFrame.
    """
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Файл не найден: {csv_path}") from e

    return df


def add_amplitude(df: pd.DataFrame) -> pd.DataFrame:
    """
    Добавляет колонку 'mean_abs_amplitude'
    """
    df = df.copy()
    mean_amplitudes = []

    for path in df["abs_path"]:
        try:
            data, _ = sf.read(path)
        except Exception as e:
            raise RuntimeError(f"Не удалось прочитать аудиофайл: {path}") from e

        if data.ndim > 1:
            data = np.mean(data, axis=1)

        mean_abs = np.mean(np.abs(data))
        mean_amplitudes.append(float(mean_abs))

    df["mean_abs_amplitude"] = mean_amplitudes
    return df


def filter_by_amplitude(df: pd.DataFrame, limit: float) -> pd.DataFrame:
    """
    Фильтрует строки, где mean_abs_amplitude > limit.
    """
    return df[df["mean_abs_amplitude"] > limit].copy()

     


def sort_by_amplitude(df: pd.DataFrame) -> pd.DataFrame:
    """
    Сортирует DataFrame по колонке 'mean_abs_amplitude'.
    """
    sorted_df = df.sort_values("mean_abs_amplitude", ascending=True).copy()
    sorted_df.reset_index(drop=True, inplace=True)
    sorted_df.index += 1
    return sorted_df