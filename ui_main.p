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
    QLabel, QListWidget, QListWidgetItem, QMainWindow,
    QMenuBar, QPushButton, QRadioButton, QSizePolicy,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(964, 769)
        MainWindow.setStyleSheet(u"/* \u0424\u043e\u043d \u043e\u043a\u043d\u0430 (\u0432 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0435 \u0431\u0443\u0434\u0435\u0442 \u0442\u0435\u043c\u043d\u044b\u0439) */\n"
"QMainWindow {\n"
"    background-color: #1e293b; \n"
"}\n"
"\n"
"/* \u0420\u0430\u043c\u043a\u0438 (\u043f\u043e\u043a\u0430\u0437\u0430\u043d\u0438\u044f \u0434\u0430\u0442\u0447\u0438\u043a\u043e\u0432) */\n"
"QGroupBox {\n"
"    border: 1px solid #475569;\n"
"    border-radius: 5px;\n"
"    margin-top: 15px;\n"
"}\n"
"\n"
"/* \u0417\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u0438 \u0438 \u043d\u0430\u0434\u043f\u0438\u0441\u0438 (\u0432 \u0434\u0438\u0437\u0430\u0439\u043d\u0435\u0440\u0435 \u0431\u0443\u0434\u0443\u0442 \u0432\u0438\u0434\u043d\u044b!) */\n"
"QLabel {\n"
"    color: black; \n"
"}\n"
"\n"
"/* \u0422\u0435\u043a\u0441\u0442 \u0432 \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u0430\u0445 \u0440\u0430\u043c\u043e\u043a */\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position:"
                        " top left;\n"
"    padding: 0 5px;\n"
"    color: black;\n"
"}\n"
"\n"
"/* \u041f\u043e\u043b\u044f \u0434\u043b\u044f \u0432\u0432\u043e\u0434\u0430 (\u0431\u0435\u043b\u044b\u0435) */\n"
"QLineEdit {\n"
"    background-color: white;\n"
"    color: black;\n"
"}\n"
"\n"
"/* \u041a\u043d\u043e\u043f\u043a\u0438 (\u0441\u0438\u043d\u0438\u0435) */\n"
"QPushButton {\n"
"    background-color: #3b82f6;\n"
"    color: white;\n"
"}\n"
"\n"
"/* \u0416\u0443\u0440\u043d\u0430\u043b (\u0447\u0435\u0440\u043d\u044b\u0439) */\n"
"QListWidget {\n"
"    background-color: #0f172a;\n"
"    color: white;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.temp_input = QLCDNumber(self.groupBox)
        self.temp_input.setObjectName(u"temp_input")

        self.gridLayout.addWidget(self.temp_input, 2, 0, 1, 1)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.hum_input = QLCDNumber(self.groupBox)
        self.hum_input.setObjectName(u"hum_input")

        self.gridLayout.addWidget(self.hum_input, 4, 0, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 3, 0, 1, 1)


        self.verticalLayout_3.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.radio_auto = QRadioButton(self.groupBox_2)
        self.radio_auto.setObjectName(u"radio_auto")

        self.verticalLayout_2.addWidget(self.radio_auto)

        self.radio_manual = QRadioButton(self.groupBox_2)
        self.radio_manual.setObjectName(u"radio_manual")

        self.verticalLayout_2.addWidget(self.radio_manual)


        self.verticalLayout_3.addWidget(self.groupBox_2)

        self.btn_on = QPushButton(self.centralwidget)
        self.btn_on.setObjectName(u"btn_on")

        self.verticalLayout_3.addWidget(self.btn_on)

        self.btn_off = QPushButton(self.centralwidget)
        self.btn_off.setObjectName(u"btn_off")

        self.verticalLayout_3.addWidget(self.btn_off)

        self.log_list = QListWidget(self.centralwidget)
        self.log_list.setObjectName(u"log_list")

        self.verticalLayout_3.addWidget(self.log_list)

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
        self.radio_manual.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439", None))
        self.btn_on.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u0432\u0435\u043d\u0442\u0438\u043b\u044f\u0442\u043e\u0440", None))
        self.btn_off.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u0432\u0435\u043d\u0442\u0438\u043b\u044f\u0442\u043e\u0440", None))
    # retranslateUi

