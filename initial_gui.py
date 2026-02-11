
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QCalendarWidget, QWidget, QPushButton, QListWidget
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import QVBoxLayout, QLineEdit, QGridLayout, QDataWidgetMapper
from PyQt5 import QtSql

from db_funcitons import create_table, get_alams_on_date, add_alarms, clear_copies


class AlarmOptions_Create(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Create New Alarm")
        #self.setGeometry(50, 50, 300, 200)
        #corner_widget = QWidget()
        # self.setCornerWidget(corner_widget)
        items = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
        layout = QGridLayout()
        self.list_widget = QListWidget(self)
        for item_text in items:
            self.list_widget.addItem(item_text)
        self.date_box = QLineEdit(self)
        layout.addWidget(self.list_widget)
        layout.addWidget(self.date_box)
        # corner_widget.setLayout(layout)
        self.setLayout(layout)

class AlarmOptions(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Set Alarms")

class CalendarApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt Calendar Widget")
        self.setGeometry(100, 100, 600, 400)

        # self.title = 5
        # self.kind = 3
        # self.date = 10
        
        # #define database:
        # self.model = QtSql.QSqlTableModel(db=db)

        # self.mapper = QDataWidgetMapper()  # Syncs widgets to the database.
        # self.mapper.setModel(self.model)

        # self.mapper.addMapping(self.title, 0)  # Map to column number
        # self.mapper.addMapping(self.kind, 1)
        # self.mapper.addMapping(self.date, 2)

        # self.model.setTable("mytable")
        # self.model.select()  # Query the database
        
        
        # Create the central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()

        self.calendar = QCalendarWidget(self)
        #self.calendar.setGeometry(50, 50, 500, 300)
        #self.calendar.setGridVisible(True)
        layout.addWidget(self.calendar)
        self.calendar.selectionChanged.connect(self.on_date_selected)

        # Connect a signal to a slot to handle date selection
        #self.calendar.selectionChanged.connect(self.on_date_selected)

        self.new_alarm_button = QPushButton("Set New Alarm Time")
        #self.new_alarm_button.move(800, 100)
        #self.new_alarm_button.clicked.connect(self.create_new_alarm_time)
        layout.addWidget(self.new_alarm_button)
        self.new_alarm_button.clicked.connect(self.create_new_alarm_time)


        central_widget.setLayout(layout) #self.setLayout(layout)
        self.show()

        

    def on_date_selected(self):
        selected_date = self.calendar.selectedDate()
        print(f"Selected date: {selected_date.toString()}")
        self.options = AlarmOptions()
        self.options.show()

    def create_new_alarm_time(self):
        self.create = AlarmOptions_Create()
        self.create.show()
        print("Created on alarm")
        

if __name__ == "__main__":
    create_table()
    app = QApplication(sys.argv)
    window = CalendarApp()
    sys.exit(app.exec_())
