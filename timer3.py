import sys
from PySide6.QtCore import QTime, QUrl, Qt, QTimer
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtMultimedia import QSoundEffect

from timer3_ui import Ui_TimeSetWindow
import resources_rc

try: 
    from ctypes import windll  # Only exists on Windows.
    myappid = "kupobox.tiny-timer.1.0"
    windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except ImportError:
    pass


class MainWindow(QMainWindow, Ui_TimeSetWindow):
    STOPS = [
        (0.0, QColor("#e53935")),   # time almost out: red
        (0.5, QColor("#fdd835")),   # halfway: yellow
        (1.0, QColor("#43a047")),   # full: green
    ]
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Tiny Timer :)")
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        self.stackedWidget.setCurrentIndex(0)

        self.time_input.valueChanged.connect(self.time_changed)

        self.start_button.clicked.connect(self.timer_set)
        self.reset_button.clicked.connect(self.reset_timer)
        self.pause_button.clicked.connect(self.pause_timer)
        self.continue_button.clicked.connect(self.continue_timer)

        self.set_progress_bar(True)

        self.sound = QSoundEffect()
        self.sound.setSource(QUrl("qrc:/sounds/parkersound.wav"))
        self.sound.setLoopCount(2)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_tick)

        # self.default_window_size = self.geometry()

    def time_changed(self):
        if self.time_input.value() == 0:
            self.start_button.setEnabled(False)
        else:
            self.start_button.setEnabled(True)

    def set_display_format(self):
        if self.countdown.time() >= QTime(1, 0):
            self.countdown.setDisplayFormat("hh:mm:ss")
        else:
            self.countdown.setDisplayFormat("mm:ss")

    def set_progress_bar(self, full=False):
        bar_full_value = 1000

        if full:
            percent = bar_full_value

            color = self.color_at(1.0).name()

            self.progressBar.setStyleSheet(f"""
                QProgressBar {{ border: none; border-radius: 6px; background: #2b2b2b; }}
                QProgressBar::chunk {{ border-radius: 6px; background-color: {color}; }}    
                """)

        else:
            t = QTime(0, 0, 0, 0)
            full_time = abs(self.full_time.msecsTo(t))
            current_time = abs(self.time_remaining.msecsTo(t))

            fraction = current_time / full_time
            percent = int(fraction * bar_full_value)

            color = self.color_at(fraction).name()

            self.progressBar.setStyleSheet(f"""
                QProgressBar {{ border: none; border-radius: 6px; background: #2b2b2b; }}
                QProgressBar::chunk {{ border-radius: 6px; background-color: {color}; }}    
                """)
        self.progressBar.setValue(percent)



    def color_at(self, t: float) -> QColor:
        t = max(0.0, min(1.0, t))
        for (p0, c0), (p1, c1) in zip(MainWindow.STOPS, MainWindow.STOPS[1:]):
            if t <= p1:
                f = (t - p0) / (p1 - p0)
                return QColor(
                    round(c0.red()   + (c1.red()   - c0.red())   * f),
                    round(c0.green() + (c1.green() - c0.green()) * f),
                    round(c0.blue()  + (c1.blue()  - c0.blue())  * f),
                )
        return MainWindow.STOPS[-1][1]

    def timer_set(self):
        self.stackedWidget.setCurrentIndex(1)
        self.pause_button.show()
        self.continue_button.hide()

        hours = self.time_input.value() // 60
        minutes = self.time_input.value() % 60
        self.full_time = QTime(hours, minutes)

        self.time_remaining = self.full_time
        self.countdown.setTime(self.full_time)
        self.set_display_format()


        # self.setWindowFlag(Qt.FramelessWindowHint, True)
        # self.show()

        self.timer.start(1000)

    def timer_tick(self):
        self.time_remaining = self.time_remaining.addSecs(-1)
        self.countdown.setTime(self.time_remaining)

        self.set_display_format()
        self.set_progress_bar()

        if self.time_remaining == QTime(0, 0):
            self.timeout()

    def reset_timer(self):
        self.stackedWidget.setCurrentIndex(0)
        self.set_progress_bar(True)
        self.pause_button.setEnabled(True)
        self.time_input.setValue(25)

        # self.setWindowFlag(Qt.FramelessWindowHint, False)
        # self.show()
        # self.setGeometry(self.default_window_size)

        if self.timer.isActive():
            self.pause_timer()

    def pause_timer(self):
        self.timer.stop()

        self.continue_button.show()
        self.pause_button.hide()

    def continue_timer(self):
        self.set_display_format()
        self.continue_button.hide()
        self.pause_button.show()

        self.timer.start(1000)

    def timeout(self):
        self.timer.stop()
        self.pause_button.setEnabled(False)

        self.sound.play()






app = QApplication(sys.argv)

window = MainWindow()
window.show()
app.exec()