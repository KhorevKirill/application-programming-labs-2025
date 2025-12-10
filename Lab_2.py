import argparse
import csv
import json
import os
import random
import re
import requests
from pathlib import Path
from typing import List

from bs4 import BeautifulSoup


class FileIterator:
    def __init__(self, source: str) -> None:
        """
        Инициализирует итератор с указанным источником
        """
        self.source = source
        self.files = self._get_files()
        self.index = 0

    def _get_files(self) -> List[str]:
        """
        Возвращает список файлов
        """
        if self.source.endswith(".csv"):
            return self._read_from_csv(self.source)
        else:
            return [str(path) for path in Path(self.source).rglob("*.mp3")]

    def _read_from_csv(self, csv_path: str) -> List[str]:
        """
        Читает абсолютные пути из CSV файла
        """
        file_list = []
        with open(csv_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                file_list.append(row["abs_path"])
        return file_list

    def __iter__(self) -> "FileIterator":
        self.index = 0
        return self

    def __next__(self) -> str:
        if self.index < len(self.files):
            result = self.files[self.index]
            self.index += 1
            return result
        else:
            raise StopIteration


def mp3_parse(html: str) -> List[str]:
    """
    Парсит JSON-LD скрипты и извлекает ссылки на MP3
    """
    soup = BeautifulSoup(html, "html.parser")
    urls = []

    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "")
        except json.JSONDecodeError:
            continue
        js = json.dumps(data)  # преобразование в json строку
        found = re.findall(r'https://assets\.mixkit\.co/[^\s"]+\.mp3', js)
        urls.extend(found)

    return list(set(urls))


def download_mp3(url: str, path: str) -> bool:
    """
    Скачивает MP3-файл по URL
    """
    try:
        resp = requests.get(url, timeout=30, stream=True)
        resp.raise_for_status()
        with open(path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        return True
    except Exception as e:
        print(f"Ошибка при скачивании {url}: {e}")
        return False


def parse_args() -> argparse.Namespace:
    """
    Парсинг командной строки
    """
    parser = argparse.ArgumentParser(description="Скачивание музыки с Mixkit.co")
    parser.add_argument(
        "--output_dir", required=True, help="Папка для сохранения всех треков"
    )
    parser.add_argument("--csv_path", required=True, help="Путь к выходному CSV-файлу")
    parser.add_argument(
        "--total_files",
        type=int,
        default=60,
        help="Общее количество файлов для скачивания",
    )
    return parser.parse_args()


def process_genre(
    genre: str, output_dir: str, csv_path: str, files_per_genre: int
) -> int:
    """
    Обрабатывает один жанр
    """
    print(f"Обрабатываем жанр: {genre}")

    try:
        url = f"https://mixkit.co/free-stock-music/{genre}/"

        headers = {"User-Agent": "Mozilla/5.0"}
        resp = requests.get(url, headers=headers)
        resp.raise_for_status()
        html = resp.text
        urls = mp3_parse(html)
        print(f"Найдено ссылок для {genre}: {len(urls)}")
        if not urls:
            print(f"Ссылки для жанра {genre} не найдены!")
            return 0

        # Выбираем случайные URL
        selected_urls = random.sample(urls, min(files_per_genre, len(urls)))
        downloaded_count = 0

        for i, url in enumerate(selected_urls):
            filename = f"{genre}_{i + 1:03d}_{os.path.basename(url.split('?')[0])}"
            file_path = os.path.join(output_dir, filename)

            print(f"Скачиваем {i + 1}/{len(selected_urls)}: {filename}")

            if download_mp3(url, file_path):
                abs_path = os.path.abspath(file_path)
                rel_path = os.path.relpath(file_path)

                with open(csv_path, "a", encoding="utf-8", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([genre, abs_path, rel_path, url])
                downloaded_count += 1

        return downloaded_count

    except Exception as e:
        print(f"Ошибка при обработке жанра {genre}: {e}")
        return 0


def csv_init(csv_path: str) -> None:
    """
    Инициализация CSV
    """
    csv_header = ["genre", "abs_path", "rel_path", "url"]
    file_mode = "a" if os.path.exists(csv_path) else "w"

    with open(csv_path, file_mode, encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        if file_mode == "w":
            writer.writerow(csv_header)


def process_genres(
    genres: list[str], output_dir: str, csv_path: str, total_files: str
) -> None:
    files_per_genre = total_files // len(genres)
    total_downloaded = 0
    for genre in genres:
        downloaded = process_genre(genre, output_dir, csv_path, files_per_genre)
        total_downloaded += downloaded
        print(f"Для жанра {genre} скачано: {downloaded} файлов")
        print(f"Всего скачано файлов: {total_downloaded}")


def main() -> None:
    try:
        args = parse_args()

        os.makedirs(args.output_dir, exist_ok=True)

        csv_init(args.csv_path)
        genres = ["rock", "jazz", "Country"]
        process_genres(genres, args.output_dir, args.csv_path, args.total_files)

        print("\nДемонстрация работы FileIterator:")
        file_iter = FileIterator(args.output_dir)
        i = 1
        for file_path in file_iter:
            print(f" {i}. {file_path}")
            i = i + 1

    except Exception as e:
        print(f"Ошибка при выполнении программы: {e}")


if __name__ == "__main__":
    main()
