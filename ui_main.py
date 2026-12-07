# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLCDNumber,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QMainWindow, QMenuBar, QPushButton, QRadioButton,
    QSizePolicy, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(964, 769)
        MainWindow.setStyleSheet(u"/* \u0422\u0435\u043c\u043d\u043e-\u0441\u0438\u043d\u0438\u0439 \u0444\u043e\u043d \u0432\u0441\u0435\u0433\u043e \u043f\u0440\u0438\u043b\u043e\u0436\u0435\u043d\u0438\u044f */\n"
"QMainWindow {\n"
"    background-color: #1e293b; \n"
"}\n"
"\n"
"/* \u041a\u0440\u0430\u0441\u0438\u0432\u044b\u0435 \u0440\u0430\u043c\u043a\u0438 \u0434\u043b\u044f \u0431\u043b\u043e\u043a\u043e\u0432 (\u041f\u043e\u043a\u0430\u0437\u0430\u043d\u0438\u044f \u0434\u0430\u0442\u0447\u0438\u043a\u043e\u0432, \u0420\u0435\u0436\u0438\u043c \u0440\u0430\u0431\u043e\u0442\u044b) */\n"
"QGroupBox {\n"
"    background-color: #2b3a4a; /* \u0427\u0443\u0442\u044c \u0441\u0432\u0435\u0442\u043b\u0435\u0435 \u0444\u043e\u043d\u0430 \u043e\u043a\u043d\u0430 */\n"
"    border: 2px solid #475569;\n"
"    border-radius: 8px;\n"
"    margin-top: 20px; /* \u041e\u0442\u0441\u0442\u0443\u043f \u0441\u0432\u0435\u0440\u0445\u0443, \u0447\u0442\u043e\u0431\u044b \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043e\u043a \u043d\u0435 \u043e\u0431\u0440\u0435"
                        "\u0437\u0430\u043b\u0441\u044f */\n"
"    padding-top: 15px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"/* \u0417\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u0438 \u0440\u0430\u043c\u043e\u043a - \u0431\u0435\u043b\u044b\u0435 \u0438 \u0447\u0438\u0442\u0430\u0435\u043c\u044b\u0435 */\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    padding: 0 5px;\n"
"    color: #ffffff; /* \u0411\u0435\u043b\u044b\u0439 \u0442\u0435\u043a\u0441\u0442 */\n"
"    left: 10px;\n"
"}\n"
"\n"
"/* \u0412\u0441\u0435 \u043e\u0441\u0442\u0430\u043b\u044c\u043d\u044b\u0435 \u043d\u0430\u0434\u043f\u0438\u0441\u0438 (\u0422\u0435\u043c\u043f\u0435\u0440\u0430\u0442\u0443\u0440\u0430, \u0412\u043b\u0430\u0436\u043d\u043e\u0441\u0442\u044c) - \u0431\u0435\u043b\u044b\u0435 */\n"
"QLabel {\n"
"    color: #ffffff; \n"
"    font-size: 14px;\n"
"}\n"
"\n"
"/* \u041f\u043e\u043b\u044f \u0432\u0432\u043e\u0434\u0430 - \u0431\u0435\u043b\u044b\u0435, \u0447\u0442\u043e\u0431\u044b \u0442\u0443"
                        "\u0434\u0430 \u043c\u043e\u0436\u043d\u043e \u0431\u044b\u043b\u043e \u043f\u0435\u0447\u0430\u0442\u0430\u0442\u044c */\n"
"QLineEdit {\n"
"    background-color: #ffffff; \n"
"    color: #000000; \n"
"    border-radius: 4px;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"/* \u041a\u043d\u043e\u043f\u043a\u0438 - \u0441\u0438\u043d\u0438\u0435 */\n"
"QPushButton {\n"
"    background-color: #3b82f6; \n"
"    color: #ffffff;\n"
"    border-radius: 6px;\n"
"    padding: 10px;\n"
"    font-weight: bold;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #2563eb; \n"
"}\n"
"\n"
"/* \u0416\u0443\u0440\u043d\u0430\u043b - \u0442\u0435\u043c\u043d\u044b\u0439 \u0441 \u0437\u0435\u043b\u0435\u043d\u044b\u043c \u0442\u0435\u043a\u0441\u0442\u043e\u043c */\n"
"QListWidget {\n"
"    background-color: #0f172a;\n"
"    color: #4ade80; \n"
"    border: 1px solid #475569;\n"
"    border-radius: 4px;\n"
"}\n"
"\n"
"/* \u041a\u0440\u0443\u0436\u043e\u0447\u043a\u0438 \u0440\u0435\u0436\u0438\u043c\u043e\u0432 - \u0431\u0435\u043b\u044b"
                        "\u0435 */\n"
"QRadioButton {\n"
"    color: #ffffff; \n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.verticalLayout_2.addWidget(self.label)

        self.temp_input = QLCDNumber(self.groupBox)
        self.temp_input.setObjectName(u"temp_input")
        self.temp_input.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        self.verticalLayout_2.addWidget(self.temp_input)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_2.addWidget(self.label_2)

        self.hum_input = QLCDNumber(self.groupBox)
        self.hum_input.setObjectName(u"hum_input")
        self.hum_input.setEnabled(True)
        self.hum_input.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        self.verticalLayout_2.addWidget(self.hum_input)


        self.gridLayout.addWidget(self.groupBox, 0, 0, 1, 1)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout = QVBoxLayout(self.groupBox_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.radio_auto = QRadioButton(self.groupBox_2)
        self.radio_auto.setObjectName(u"radio_auto")

        self.verticalLayout.addWidget(self.radio_auto)

        self.label_3 = QLabel(self.groupBox_2)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.temp_threshold = QLineEdit(self.groupBox_2)
        self.temp_threshold.setObjectName(u"temp_threshold")

        self.verticalLayout.addWidget(self.temp_threshold)

        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout.addWidget(self.label_4)

        self.hum_threshold = QLineEdit(self.groupBox_2)
        self.hum_threshold.setObjectName(u"hum_threshold")

        self.verticalLayout.addWidget(self.hum_threshold)

        self.radio_manual = QRadioButton(self.groupBox_2)
        self.radio_manual.setObjectName(u"radio_manual")

        self.verticalLayout.addWidget(self.radio_manual)


        self.gridLayout.addWidget(self.groupBox_2, 1, 0, 1, 1)

        self.btn_on = QPushButton(self.centralwidget)
        self.btn_on.setObjectName(u"btn_on")

        self.gridLayout.addWidget(self.btn_on, 2, 0, 1, 1)

        self.btn_off = QPushButton(self.centralwidget)
        self.btn_off.setObjectName(u"btn_off")

        self.gridLayout.addWidget(self.btn_off, 3, 0, 1, 1)

        self.log_list = QListWidget(self.centralwidget)
        self.log_list.setObjectName(u"log_list")

        self.gridLayout.addWidget(self.log_list, 4, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0421\u0438\u0441\u0442\u0435\u043c\u0430 \u0441\u0443\u0448\u043a\u0438 \u043e\u0434\u0435\u0436\u0434\u044b", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u043d\u0438\u044f \u0434\u0430\u0442\u0447\u0438\u043a\u043e\u0432", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043c\u043f\u0435\u0440\u0430\u0442\u0443\u0440\u0430:", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043b\u0430\u0436\u043d\u043e\u0441\u0442\u044c:", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0436\u0438\u043c \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.radio_auto.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0440\u043e\u0433 t \u00b0\u0421", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0440\u043e\u0433 \u0432\u043b\u0430\u0436\u043d\u043e\u0441\u0442\u0438", None))
        self.radio_manual.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439", None))
        self.btn_on.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u0432\u0435\u043d\u0442\u0438\u043b\u044f\u0442\u043e\u0440", None))
        self.btn_off.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u0432\u0435\u043d\u0442\u0438\u043b\u044f\u0442\u043e\u0440", None))
    # retranslateUi

