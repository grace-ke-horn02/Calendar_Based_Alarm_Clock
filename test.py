import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QCalendarWidget, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calendar App")
        self.setGeometry(100, 100, 400, 300)

        # Create the central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Create layout
        layout = QVBoxLayout()

        # Add calendar widget
        self.calendar = QCalendarWidget()
        layout.addWidget(self.calendar)

        # Add button
        self.button = QPushButton("Show Selected Date")
        layout.addWidget(self.button)

        # Connect button click
        self.button.clicked.connect(self.show_selected_date)

        # Set layout to central widget
        central_widget.setLayout(layout)

    def show_selected_date(self):
        selected_date = self.calendar.selectedDate()
        print("Selected date:", selected_date.toString("yyyy-MM-dd"))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
