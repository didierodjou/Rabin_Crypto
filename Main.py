import random
import time
from Generate_keys import KeysRabin
from RABINA import Rabin_CST, Write_data, f_txt, Read_data, split_text, str_to_int


from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox, QFileDialog
from RBN import Ui_MainWindow
from ENCR import Ui_MainWindow as ui_
from DECR import Ui_MainWindow as ui__



def int_to_hex(number):
    return hex(number)[2:]
class mywindow_RABIN(QtWidgets.QMainWindow):

    def __init__(self, ui) -> None:
        super(mywindow_RABIN, self).__init__()
        self.window = QtWidgets.QMainWindow()
        self.ui = ui
        self.window2 = QtWidgets.QMainWindow()
        self.window3 = QtWidgets.QMainWindow()
        self.ui_ = ui_()
        self.ui__ = ui__()
        self.ui_.setupUi(self.window2)
        self.ui__.setupUi(self.window3)


    def show_ms(self, txt):
        msg = QMessageBox()
        msg.setWindowTitle("Информация")
        msg.setText(txt)
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()

    def keysGeneration(self):
        n_bits_ = self.ui.lineEdit.text()
        if n_bits_ == '' or not n_bits_.isnumeric():
            self.show_ms('Размер ключа не правильно задан')
        else:
            start_time = time.time()
            # Генерация ключей с битностью 1024
            bits = int(n_bits_)//2
            GK = KeysRabin(n_bits_)
            public_key, private_p, private_q= GK.generate_keypair(bits)
            keys = f_txt([str(public_key), str(private_p), str(private_q)], '\n')
            Write_data('Keys.txt', keys)
            end_time = time.time()
            time_taken = end_time - start_time
            self.ui.textBrowser_6.setText(f"Время, затраченное на генерацию ключей: {time_taken}")

            self.show_ms('Генерация ключей успешна произведена')
            self.ui.textBrowser_2.setText(f"{format(public_key,'X')}")
            self.ui.textBrowser_3.setText(f"{format(private_p,'X')}")
            self.ui.textBrowser_4.setText(f"{format(private_q,'X')}")

    def process_array(self, array, t):
        if not array:
            return
        progress_step = 100 / len(array)
        progress = 0
        for elem in range(len(array) + 1):
            self.ui.progressBar.setValue(int(progress))
            # Simule une petite pause (optionnel)
            time.sleep(t)
            progress += progress_step

    def GetEncryption(self):

        path = self.ui.textBrowser.toPlainText()
        if path == '':
            self.show_ms('Выберите файл для шифрования')
        else:
            start_time = time.time()
            msg_ = Read_data(path)

            msg = split_text(msg_, 30)
            key_ = Read_data('keys.txt').split('\n')
            public_key_ = int(key_[0])
            private_p_ = int(key_[1])
            private_q_ = int(key_[2])
            #b_ = int(key_[3])
            RB = Rabin_CST()

            self.ui.textBrowser_2.setText(f"{format(public_key_, 'X')}")
            self.ui.textBrowser_3.setText(f"{format(private_p_, 'X')}")
            self.ui.textBrowser_4.setText(f"{format(private_q_, 'X')}")

            plaintext = [int.from_bytes(msg_block.encode('utf-8'), byteorder='big') for msg_block in msg]
            ciphertext = [RB.encryption(plaintext_block, public_key_) for plaintext_block in plaintext]
            self.process_array(ciphertext, 0.1)

            Write_data('ciphertext.txt', f_txt(ciphertext, ' '))
            self.ui_.textBrowser.setText(f"{''.join([format(ciphertext_, 'X') for ciphertext_ in ciphertext])}")
            # print("\nCipher:", ciphertext)
            end_time = time.time()
            time_taken = end_time - start_time
            self.ui.textBrowser_6.setText(f"Время, затраченное на шифрование : {time_taken}")
            self.show_ms('Документ успешно зашифрован')

    def GetDecryption(self):
        path = self.ui.textBrowser_5.toPlainText()
        if path == '':
            self.show_ms('Выберите файл зашифрованных данных')
        else:
            start_time = time.time()

            key_ = Read_data('keys.txt').split('\n')
            ciphertext_ = str_to_int(Read_data(f"{path}").split(' '))
            private_p_ = int(key_[1])
            private_q_ = int(key_[2])
            #b_ = int(key_[3])
            RB = Rabin_CST()

            self.ui.textBrowser_3.setText(f"{format(private_p_, 'X')}")
            self.ui.textBrowser_4.setText(f"{format(private_q_, 'X')}")
            plaintext_ = [RB.decryption(int(ciphertext__), private_p_, private_q_) for ciphertext__ in
                          ciphertext_]

            st = [format(plaintext__, 'x') for plaintext__ in plaintext_]
            plaintext = ''.join(RB.getPlaintext(st))
            self.process_array(plaintext_, 0.2)

            Write_data('plaintext.txt', plaintext)
            self.ui__.textBrowser.setText(f"{plaintext}")
            end_time = time.time()
            time_taken = end_time - start_time
            self.ui.textBrowser_6.setText(f"Время, затраченное на расшифрование : {time_taken}")
            self.show_ms('Документ успешно расшифрован')

    def open_dialog_box(self):
        filename = QFileDialog.getOpenFileName()
        path = filename[0]
        return path

    def pushButton_handler(self):
        self.ui.textBrowser.setText(f"{self.open_dialog_box()}")

    def pushButton_handler_(self):
        self.ui.textBrowser_5.setText(f"{self.open_dialog_box()}")

    def Actions(self):
        self.ui.pushButton_BRS.clicked.connect(lambda: self.pushButton_handler())
        self.ui.pushButton_BRS_2.clicked.connect(lambda: self.pushButton_handler_())
        self.ui.pushButton_K.clicked.connect(lambda: self.keysGeneration())
        self.ui.pushButton_EN.clicked.connect(lambda: self.GetEncryption())
        self.ui.pushButton_DEC.clicked.connect(lambda: self.GetDecryption())
        self.ui.pushButton_ENCR.clicked.connect(lambda: self.window2.show())
        self.ui.pushButton_DECR.clicked.connect(lambda: self.window3.show())


if __name__ == '__main__':
    import sys

    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    application = mywindow_RABIN(ui)
    application.Actions()
    sys.exit(app.exec_())
