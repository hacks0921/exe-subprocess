import sys
import subprocess
from PyQt5 import QtWidgets


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EXE Launcher - Demo")
        self.resize(600, 360)

        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        layout = QtWidgets.QVBoxLayout(central)

        btn_layout = QtWidgets.QHBoxLayout()
        self.btn1 = QtWidgets.QPushButton("Notepad")
        self.btn2 = QtWidgets.QPushButton("Calculator")
        self.btn3 = QtWidgets.QPushButton("Paint")
        self.btn4 = QtWidgets.QPushButton("Run Log_Monitering")
        btn_layout.addWidget(self.btn1)
        btn_layout.addWidget(self.btn2)
        btn_layout.addWidget(self.btn3)
        btn_layout.addWidget(self.btn4)

        layout.addLayout(btn_layout)

        self.log = QtWidgets.QPlainTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(self.log)

        self.btn1.clicked.connect(lambda: self.run_exe(["notepad.exe"]))
        self.btn2.clicked.connect(lambda: self.run_exe(["calc.exe"]))
        self.btn3.clicked.connect(lambda: self.run_exe(["mspaint.exe"]))
        # user-provided exe path
        self.btn4.clicked.connect(lambda: self.run_exe([r"D:\Antigravity\Machine_Log_Monitering(RPA)\dist\Log_Monitering.exe"]))

    def run_exe(self, cmd_list):
        try:
            proc = subprocess.Popen(cmd_list, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
            self.log.appendPlainText(f"Started: {cmd_list}  PID={getattr(proc, 'pid', 'N/A')}")
        except FileNotFoundError:
            self.log.appendPlainText(f"File not found: {cmd_list}")
        except PermissionError:
            self.log.appendPlainText(f"Permission denied: {cmd_list}")
        except Exception as e:
            self.log.appendPlainText(f"Error starting {cmd_list}: {e}")


def main():
    app = QtWidgets.QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
