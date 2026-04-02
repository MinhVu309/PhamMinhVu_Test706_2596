import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from UI.rsa import Ui_Dialog
import requests

BASE_URL = "http://127.0.0.1:5000"

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # Connect buttons to functions
        self.ui.btn_generatekeys.clicked.connect(self.call_api_gen_keys)
        self.ui.pushButton.clicked.connect(self.call_api_encrypt)       # Encrypt
        self.ui.pushButton_2.clicked.connect(self.call_api_decrypt)     # Decrypt
        self.ui.txt_sign.clicked.connect(self.call_api_sign)            # Sign
        self.ui.btn_verify.clicked.connect(self.call_api_verify)        # Verify

    # ─── Generate Keys ────────────────────────────────────────────────
    def call_api_gen_keys(self):
        url = f"{BASE_URL}/api/rsa/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                self.show_message("Success", data["message"])
            else:
                self.show_message("Error", "Failed to generate keys")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % str(e))

    # ─── Encrypt ──────────────────────────────────────────────────────
    def call_api_encrypt(self):
        url = f"{BASE_URL}/api/rsa/encrypt"
        payload = {
            "message": self.ui.txt_plaintext.toPlainText(),
            "key_type": "public"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.btn_ciphertext.setPlainText(data["encrypted_message"])
                self.show_message("Success", "Encrypted Successfully")
            else:
                self.show_message("Error", "Encryption failed")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % str(e))

    # ─── Decrypt ──────────────────────────────────────────────────────
    def call_api_decrypt(self):
        url = f"{BASE_URL}/api/rsa/decrypt"
        payload = {
            "ciphertext": self.ui.btn_ciphertext.toPlainText(),
            "key_type": "private"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plaintext.setPlainText(data["decrypted_message"])
                self.show_message("Success", "Decrypted Successfully")
            else:
                self.show_message("Error", "Decryption failed")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % str(e))

    # ─── Sign ─────────────────────────────────────────────────────────
    def call_api_sign(self):
        url = f"{BASE_URL}/api/rsa/sign"
        payload = {
            "message": self.ui.txt_information.toPlainText(),
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_signature.setPlainText(data["signature"])
                self.show_message("Success", "Signed Successfully")
            else:
                self.show_message("Error", "Sign failed")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % str(e))

    # ─── Verify ───────────────────────────────────────────────────────
    def call_api_verify(self):
        url = f"{BASE_URL}/api/rsa/verify"
        payload = {
            "message": self.ui.txt_information.toPlainText(),
            "signature": self.ui.txt_signature.toPlainText()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    self.show_message("Success", "verified: true")
                else:
                    self.show_message("Warning", "verified: fail")
            else:
                self.show_message("Error", "Verify failed")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % str(e))

    # ─── Helper ───────────────────────────────────────────────────────
    def show_message(self, title, text):
        msg = QMessageBox()
        if title == "Success":
            msg.setIcon(QMessageBox.Information)
        elif title == "Warning":
            msg.setIcon(QMessageBox.Warning)
        else:
            msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle(title)
        msg.setText(text)
        msg.exec_()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
