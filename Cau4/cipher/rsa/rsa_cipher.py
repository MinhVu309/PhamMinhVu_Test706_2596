import rsa, os

KEYS_DIR = os.path.join(os.path.dirname(__file__), 'keys')

if not os.path.exists(KEYS_DIR):
    os.makedirs(KEYS_DIR)

class RSACipher:

    def __init__(self):
        pass

    # gen_keys => ./rsa/keys
    def generate_keys(self):
        (public_key, private_key) = rsa.newkeys(2048)
        with open(os.path.join(KEYS_DIR, 'publicKey.pem'), 'wb') as p:
            p.write(public_key.save_pkcs1('PEM'))
        with open(os.path.join(KEYS_DIR, 'privateKey.pem'), 'wb') as p:
            p.write(private_key.save_pkcs1('PEM'))

    # load_keys => trả về public_key trước, private_key sau
    def load_keys(self):
        with open(os.path.join(KEYS_DIR, 'publicKey.pem'), 'rb') as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        with open(os.path.join(KEYS_DIR, 'privateKey.pem'), 'rb') as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        return public_key, private_key

    # encrypt
    def encrypt(self, message, key):
        return rsa.encrypt(message.encode('utf-8'), key)

    # decrypt
    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode('utf-8')
        except rsa.DecryptionError:
            return False

    # sign => message, private_key, SHA-256
    def sign(self, message, key):
        return rsa.sign(message.encode('utf-8'), key, 'SHA-256')

    # verify => message, sign, SHA-256
    def verify(self, message, signature, key):
        try:
            return rsa.verify(message.encode('utf-8'), signature, key) == 'SHA-256'
        except rsa.VerificationError:
            return False
