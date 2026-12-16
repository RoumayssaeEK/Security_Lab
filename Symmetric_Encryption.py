import os 
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=128)
print(f"Generated Key: {key.hex()}")

aesgcm = AESGCM(key)

plaintext = b"Hello, World!"
nonce = os.urandom(12)  

ciphertext = aesgcm.encrypt(nonce, plaintext, None)
print(f"Ciphertext: {ciphertext.hex()}")

decrypted_plaintext = aesgcm.decrypt(nonce, ciphertext, None)
print(f"Decrypted Plaintext: {decrypted_plaintext.decode()}")

wrong_key = AESGCM.generate_key(bit_length=128)
print(f"Wrong Key: {wrong_key.hex()}")

try:
    aesgcm_wrong = AESGCM(wrong_key)
    decrypted_with_wrong_key = aesgcm_wrong.decrypt(nonce, ciphertext, None)
    print(f"Decrypted with Wrong Key: {decrypted_with_wrong_key.decode()}")
except Exception as e:
    print(f"Decryption failed with wrong key")

    