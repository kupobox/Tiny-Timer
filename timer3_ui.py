# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'timer-test3.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QHBoxLayout, QMainWindow,
    QProgressBar, QPushButton, QSizePolicy, QSpinBox,
    QStackedWidget, QTimeEdit, QVBoxLayout, QWidget)
import resources_rc

class Ui_TimeSetWindow(object):
    def setupUi(self, TimeSetWindow):
        if not TimeSetWindow.objectName():
            TimeSetWindow.setObjectName(u"TimeSetWindow")
        TimeSetWindow.resize(280, 136)
        TimeSetWindow.setMinimumSize(QSize(280, 136))
        TimeSetWindow.setMaximumSize(QSize(16777215, 136))
        icon = QIcon()
        icon.addFile(u":/icons/icon.ico", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        TimeSetWindow.setWindowIcon(icon)
        self.centralwidget = QWidget(TimeSetWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.progressBar = QProgressBar(self.centralwidget)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setStyleSheet(u"QProgressBar {\n"
"        border: none;\n"
"        border-radius: 6px;\n"
"        background: #2b2b2b;\n"
"        height: 12px;\n"
"    }\n"
"    QProgressBar::chunk {\n"
"        border-radius: 6px;\n"
"        background-color: #4caf50;\n"
"    }")
        self.progressBar.setMaximum(1000)
        self.progressBar.setValue(1000)
        self.progressBar.setTextVisible(False)
        self.progressBar.setInvertedAppearance(False)

        self.verticalLayout.addWidget(self.progressBar)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"QStackedWidget {\n"
"	padding: -10px;\n"
"}")
        self.time_set_page = QWidget()
        self.time_set_page.setObjectName(u"time_set_page")
        self.verticalLayout_2 = QVBoxLayout(self.time_set_page)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.time_input = QSpinBox(self.time_set_page)
        self.time_input.setObjectName(u"time_input")
        self.time_input.setMinimumSize(QSize(230, 50))
        font = QFont()
        font.setPointSize(24)
        self.time_input.setFont(font)
        self.time_input.setStyleSheet(u"")
        self.time_input.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)
        self.time_input.setMinimum(1)
        self.time_input.setMaximum(999)
        self.time_input.setSingleStep(5)
        self.time_input.setValue(25)

        self.verticalLayout_2.addWidget(self.time_input)

        self.start_button = QPushButton(self.time_set_page)
        self.start_button.setObjectName(u"start_button")
        self.start_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.MediaPlaybackStart))
        self.start_button.setIcon(icon1)
        self.start_button.setIconSize(QSize(16, 16))
        self.start_button.setFlat(False)

        self.verticalLayout_2.addWidget(self.start_button)

        self.stackedWidget.addWidget(self.time_set_page)
        self.countdown_page = QWidget()
        self.countdown_page.setObjectName(u"countdown_page")
        self.verticalLayout_3 = QVBoxLayout(self.countdown_page)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.countdown = QTimeEdit(self.countdown_page)
        self.countdown.setObjectName(u"countdown")
        self.countdown.setMinimumSize(QSize(200, 50))
        self.countdown.setMaximumSize(QSize(16777215, 50))
        font1 = QFont()
        font1.setPointSize(24)
        font1.setBold(False)
        self.countdown.setFont(font1)
        self.countdown.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.countdown.setWrapping(False)
        self.countdown.setFrame(False)
        self.countdown.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.countdown.setReadOnly(True)
        self.countdown.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.countdown.setDateTime(QDateTime(QDate(2000, 1, 1), QTime(0, 25, 0)))
        self.countdown.setTime(QTime(0, 25, 0))

        self.verticalLayout_3.addWidget(self.countdown)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pause_button = QPushButton(self.countdown_page)
        self.pause_button.setObjectName(u"pause_button")
        self.pause_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pause_button.setStyleSheet(u"QPushButton {\n"
"\n"
"}")
        icon2 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.MediaPlaybackPause))
        self.pause_button.setIcon(icon2)
        self.pause_button.setFlat(False)

        self.horizontalLayout.addWidget(self.pause_button)

        self.continue_button = QPushButton(self.countdown_page)
        self.continue_button.setObjectName(u"continue_button")
        self.continue_button.setEnabled(True)
        self.continue_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.continue_button.setStyleSheet(u"QPushButton {\n"
"\n"
"}")
        self.continue_button.setIcon(icon1)
        self.continue_button.setFlat(False)

        self.horizontalLayout.addWidget(self.continue_button)

        self.reset_button = QPushButton(self.countdown_page)
        self.reset_button.setObjectName(u"reset_button")
        self.reset_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon3 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.ViewRestore))
        self.reset_button.setIcon(icon3)

        self.horizontalLayout.addWidget(self.reset_button)


        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.stackedWidget.addWidget(self.countdown_page)

        self.verticalLayout.addWidget(self.stackedWidget)

        TimeSetWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(TimeSetWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(TimeSetWindow)
    # setupUi

    def retranslateUi(self, TimeSetWindow):
        TimeSetWindow.setWindowTitle(QCoreApplication.translate("TimeSetWindow", u"MainWindow", None))
        self.time_input.setSuffix(QCoreApplication.translate("TimeSetWindow", u" mins", None))
        self.start_button.setText(QCoreApplication.translate("TimeSetWindow", u" Start", None))
#if QT_CONFIG(tooltip)
        self.countdown.setToolTip("")
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(statustip)
        self.countdown.setStatusTip(QCoreApplication.translate("TimeSetWindow", u"test", None))
#endif // QT_CONFIG(statustip)
        self.countdown.setDisplayFormat(QCoreApplication.translate("TimeSetWindow", u"hh:mm:ss", None))
        self.pause_button.setText(QCoreApplication.translate("TimeSetWindow", u" Pause", None))
        self.continue_button.setText(QCoreApplication.translate("TimeSetWindow", u" Continue", None))
        self.reset_button.setText(QCoreApplication.translate("TimeSetWindow", u" Reset", None))
    # retranslateUi

