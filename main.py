from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QFormLayout, QLabel, QLineEdit, QComboBox, QCheckBox, QPushButton,
    QTableWidget, QTableWidgetItem, QAbstractItemView, QStatusBar
)
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Моя библиотека")
        self.resize(800, 700)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout()
        central.setLayout(main_layout)

        form_widget = QWidget()
        form_layout = QVBoxLayout()
        form_widget.setLayout(form_layout)

        form_title = QLabel("Добавить книгу")
        form_title.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        form_layout.addWidget(form_title)

        fields_layout = QFormLayout()
        self.title_edit = QLineEdit()
        self.author_edit = QLineEdit()
        self.year_edit = QLineEdit()
        self.genre_combo = QComboBox()
        self.genre_combo.addItems(["Роман", "Детектив", "Фантастика"]) 
        self.read_check = QCheckBox("Прочитано")

        fields_layout.addRow("Название:", self.title_edit)
        fields_layout.addRow("Автор:", self.author_edit)
        fields_layout.addRow("Год:", self.year_edit)
        fields_layout.addRow("Жанр:", self.genre_combo)
        fields_layout.addRow("", self.read_check)

        form_layout.addLayout(fields_layout)

        buttons_widget = QWidget()
        buttons_layout = QHBoxLayout()
        buttons_widget.setLayout(buttons_layout)

        add_btn = QPushButton("Добавить")
        clear_btn = QPushButton("Очистить")
        exit_btn = QPushButton("Выход")

        add_btn.clicked.connect(self.add_book)
        clear_btn.clicked.connect(self.clear_form)
        exit_btn.clicked.connect(self.close)

        buttons_layout.addWidget(add_btn)
        buttons_layout.addWidget(clear_btn)
        buttons_layout.addWidget(exit_btn)

        form_layout.addWidget(buttons_widget)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Название", "Автор", "Год", "Жанр", "Прочитано"])
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSortingEnabled(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        main_layout.addWidget(form_widget, 1)
        main_layout.addWidget(self.table, 2)
        self.status = QStatusBar()
        self.setStatusBar(self.status)

    def add_book(self):
        title = self.title_edit.text().strip()
        author = self.author_edit.text().strip()
        year = self.year_edit.text().strip()
        genre = self.genre_combo.currentText()
        read = "Да" if self.read_check.isChecked() else "Нет"

        row = self.table.rowCount()
        self.table.insertRow(row)

        items = [title, author, year, genre, read]
        for col, text in enumerate(items):
            item = QTableWidgetItem(text)
            item.setFlags(Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEnabled)
            self.table.setItem(row, col, item)

        self.status.showMessage(f"Книга \"{title}\" добавлена", 4000)
        self.clear_form(clear_status=False)

    def clear_form(self, clear_status=True):
        self.title_edit.clear()
        self.author_edit.clear()
        self.year_edit.clear()
        self.genre_combo.setCurrentIndex(0)
        self.read_check.setChecked(False)
        if clear_status:
            self.status.showMessage("Форма очищена", 2000)


if __name__ == '__main__':
    import sys

    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
