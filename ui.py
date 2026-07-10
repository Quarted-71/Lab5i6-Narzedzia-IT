import sys

from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from convert import convert, get_format
from converter.errors import ConversionError

FILE_FILTER = "Obsługiwane pliki (*.json *.xml *.yml *.yaml);;Wszystkie pliki (*)"


class ConversionWorker(QThread):
    """Wykonuje konwersję w osobnym wątku, aby nie blokować interfejsu."""

    succeeded = pyqtSignal(str, str)
    failed = pyqtSignal(str)

    def __init__(self, source, destination):
        super().__init__()
        self.source = source
        self.destination = destination

    def run(self):
        try:
            convert(self.source, self.destination)
        except ConversionError as e:
            self.failed.emit(str(e))
        except Exception as e:  # zabezpieczenie przed nieprzewidzianymi błędami
            self.failed.emit(f"Nieoczekiwany błąd: {e}")
        else:
            self.succeeded.emit(self.source, self.destination)


class ConverterWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konwerter JSON / XML / YAML")
        self.worker = None
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout()

        self.src_edit = QLineEdit()
        src_btn = QPushButton("Wybierz...")
        src_btn.clicked.connect(self._pick_source)
        src_row = QHBoxLayout()
        src_row.addWidget(self.src_edit)
        src_row.addWidget(src_btn)

        self.dst_edit = QLineEdit()
        dst_btn = QPushButton("Wybierz...")
        dst_btn.clicked.connect(self._pick_destination)
        dst_row = QHBoxLayout()
        dst_row.addWidget(self.dst_edit)
        dst_row.addWidget(dst_btn)

        self.convert_btn = QPushButton("Konwertuj")
        self.convert_btn.clicked.connect(self._start_conversion)

        self.status_label = QLabel("")

        layout.addWidget(QLabel("Plik źródłowy:"))
        layout.addLayout(src_row)
        layout.addWidget(QLabel("Plik docelowy:"))
        layout.addLayout(dst_row)
        layout.addWidget(self.convert_btn)
        layout.addWidget(self.status_label)
        self.setLayout(layout)

    def _pick_source(self):
        path, _ = QFileDialog.getOpenFileName(self, "Wybierz plik źródłowy", "", FILE_FILTER)
        if path:
            self.src_edit.setText(path)

    def _pick_destination(self):
        path, _ = QFileDialog.getSaveFileName(self, "Wybierz plik docelowy", "", FILE_FILTER)
        if path:
            self.dst_edit.setText(path)

    def _start_conversion(self):
        source = self.src_edit.text().strip()
        destination = self.dst_edit.text().strip()

        if not source or not destination:
            QMessageBox.warning(self, "Błąd", "Podaj plik źródłowy i docelowy.")
            return

        try:
            get_format(source)
            get_format(destination)
        except ConversionError as e:
            QMessageBox.warning(self, "Błąd", str(e))
            return

        self.convert_btn.setEnabled(False)
        self.status_label.setText("Konwertowanie...")

        self.worker = ConversionWorker(source, destination)
        self.worker.succeeded.connect(self._on_success)
        self.worker.failed.connect(self._on_error)
        self.worker.start()

    def _on_success(self, source, destination):
        self.convert_btn.setEnabled(True)
        self.status_label.setText(f"Gotowe: {destination}")

    def _on_error(self, message):
        self.convert_btn.setEnabled(True)
        self.status_label.setText("Błąd konwersji")
        QMessageBox.critical(self, "Błąd konwersji", message)


def main():
    app = QApplication(sys.argv)
    window = ConverterWindow()
    window.resize(480, 180)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
