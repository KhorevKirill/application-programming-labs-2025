import csv
from pathlib import Path
from typing import List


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

    def reset(self) -> None:
        self.index = 0

    def prev(self) -> str:
        if not self.files:
            raise StopIteration("Нет файлов")
        self.index -= 1
        return self.files[self.index]
