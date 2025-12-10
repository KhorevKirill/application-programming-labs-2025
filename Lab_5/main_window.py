import os
import sys

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QMessageBox
)
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtCore import Qt, QUrl

from Lab_2 import FileIterator  


class AudioPlayer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.file_iterator = None
        self.current_track_path = None
        self.player = QMediaPlayer()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Аудиоплеер")
        self.setGeometry(150, 150, 700, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()

        load_layout = QHBoxLayout()
        self.btn_load_csv = QPushButton("Загрузить из CSV")
        self.btn_load_folder = QPushButton("Загрузить из папки")
        self.btn_load_csv.clicked.connect(self.load_from_csv)
        self.btn_load_folder.clicked.connect(self.load_from_folder)
        load_layout.addWidget(self.btn_load_csv)
        load_layout.addWidget(self.btn_load_folder)
        layout.addLayout(load_layout)

        layout.addStretch()

        self.track_name_label = QLabel("Трек: —")
        self.track_name_label.setAlignment(Qt.AlignCenter)
        self.track_name_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(self.track_name_label)

        self.duration_label = QLabel("Длительность: —")
        self.duration_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.duration_label)

        controls_layout = QHBoxLayout()
        self.btn_prev = QPushButton("« Назад")
        self.btn_play = QPushButton("▶ Воспроизведение")
        self.btn_next = QPushButton("Вперёд »")
        self.btn_prev.clicked.connect(self.prev_track)
        self.btn_play.clicked.connect(self.toggle_play_pause)
        self.btn_next.clicked.connect(self.next_track)
        controls_layout.addWidget(self.btn_prev)
        controls_layout.addWidget(self.btn_play)
        controls_layout.addWidget(self.btn_next)
        layout.addLayout(controls_layout)

        self.position_label = QLabel("0 / 0")
        self.position_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.position_label)

        layout.addStretch()
        central_widget.setLayout(layout)

        self.player.durationChanged.connect(self.update_duration)
        self.player.mediaStatusChanged.connect(self.on_media_end)

        self.update_ui_state()

    def load_from_csv(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Выберите CSV-файл", "", "CSV Files (*.csv)"
        )
        if path:
            try:
                self.file_iterator = FileIterator(path)
                if not self.file_iterator.files:
                    raise ValueError("CSV не содержит путей к файлам")
                self.next_track()
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить CSV:\n{e}")
                self.file_iterator = None
            self.update_ui_state()

    def load_from_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Выберите папку с аудиофайлами")
        if folder:
            try:
                self.file_iterator = FileIterator(folder)
                if not self.file_iterator.files:
                    raise ValueError("В папке не найдено аудиофайлов")
                self.next_track()
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить папку:\n{e}")
                self.file_iterator = None
            self.update_ui_state()

    def update_ui_state(self):
        enabled = self.file_iterator is not None and len(self.file_iterator.files) > 0
        self.btn_prev.setEnabled(enabled)
        self.btn_play.setEnabled(enabled)
        self.btn_next.setEnabled(enabled)

    def set_track(self, track_path):
        self.player.stop()
        self.current_track_path = track_path
        self.player.setMedia(QMediaContent(QUrl.fromLocalFile(track_path)))
        self.track_name_label.setText(f"Трек: {os.path.basename(track_path)}")
        self.player.play()
        self.btn_play.setText("⏸ Пауза")

        total = len(self.file_iterator.files)
        current = self.file_iterator.index 
        self.position_label.setText(f"{current} / {total}")

    def next_track(self):
        if not self.file_iterator:
            return
        try:
            track = next(self.file_iterator)
            self.set_track(track)
        except StopIteration:
            self.file_iterator.index = 0
            track = next(self.file_iterator)
            self.set_track(track)

    def prev_track(self):
        if not self.file_iterator:
            return
        if self.file_iterator.index <= 1:
            self.file_iterator.index = len(self.file_iterator.files)
        else:
            self.file_iterator.index -= 1
        track = self.file_iterator.files[self.file_iterator.index - 1]
        self.set_track(track)

    def toggle_play_pause(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.player.pause()
            self.btn_play.setText("▶ Воспроизведение")
        else:
            self.player.play()
            self.btn_play.setText("⏸ Пауза")

    def update_duration(self, duration_ms):
        if duration_ms > 0:
            total_sec = duration_ms // 1000
            minutes = total_sec // 60
            seconds = total_sec % 60
            self.duration_label.setText(f"Длительность: {minutes}:{seconds:02d}")

    def on_media_end(self):
        if self.player.mediaStatus() == QMediaPlayer.EndOfMedia:
            self.next_track()


def main():
    app = QApplication(sys.argv)
    player = AudioPlayer()
    player.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()