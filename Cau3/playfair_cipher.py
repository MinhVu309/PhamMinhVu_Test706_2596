import sys
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, BASE_DIR)

from PyQt5.QtWidgets import QApplication, QMainWindow
from UI.playfair import Ui_MainWindow     
from Playfair.playfair_cipher import PlayFairCipher  


class PlayFairApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.cipher = PlayFairCipher()

        self.ui.btnEncrypt.clicked.connect(self.encrypt)
        self.ui.btnDecrypt.clicked.connect(self.decrypt)
        self.ui.btnClear.clicked.connect(self.clear_all)

    def get_matrix(self):
        key = self.ui.inputKey.text().strip()
        if not key:
            self.ui.labelStatus.setText("Trạng thái: ⚠ Vui lòng nhập khóa!")
            return None
        if not key.isalpha():
            self.ui.labelStatus.setText("Trạng thái: ⚠ Khóa chỉ được chứa chữ cái!")
            return None
        return self.cipher.create_matrix_key(key)

    def show_matrix(self, matrix):
        lines = ["  ".join(row) for row in matrix]
        self.ui.outputMatrix.setText("\n".join(lines))

    def encrypt(self):
        matrix = self.get_matrix()
        if matrix is None:
            return
        text = self.ui.inputPlaintext.toPlainText().strip()
        if not text:
            self.ui.labelStatus.setText("Trạng thái: ⚠ Vui lòng nhập văn bản gốc!")
            return
        try:
            result = self.cipher.playfair_encrypt(text, matrix)
            self.ui.outputText.setText(result)
            self.show_matrix(matrix)
            self.ui.labelStatus.setText("Trạng thái: ✔ Mã hóa thành công.")
        except Exception as e:
            self.ui.labelStatus.setText(f"Trạng thái: ✖ Lỗi - {str(e)}")

    def decrypt(self):
        matrix = self.get_matrix()
        if matrix is None:
            return
        text = self.ui.inputPlaintext.toPlainText().strip()
        if not text:
            self.ui.labelStatus.setText("Trạng thái: ⚠ Vui lòng nhập văn bản mã hóa!")
            return
        try:
            result = self.cipher.playfair_decrypt(text, matrix)
            self.ui.outputText.setText(result)
            self.show_matrix(matrix)
            self.ui.labelStatus.setText("Trạng thái: ✔ Giải mã thành công.")
        except Exception as e:
            self.ui.labelStatus.setText(f"Trạng thái: ✖ Lỗi - {str(e)}")

    def clear_all(self):
        self.ui.inputKey.clear()
        self.ui.inputPlaintext.clear()
        self.ui.outputText.clear()
        self.ui.outputMatrix.clear()
        self.ui.labelStatus.setText("Trạng thái: Sẵn sàng.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayFairApp()
    window.show()
    sys.exit(app.exec_())