# Security Lab

This project contains simple Python exercises about cryptography and data security.

## Exercises

- `Symmetric_Encryption.py` — encrypts and decrypts a message with AES-GCM.
- `Asymetric_Encryption.py` — encrypts and decrypts a message with RSA.
- `rsa_digital_signature.py` — creates and verifies RSA digital signatures.
- `key_exchange_ecdh.py` — demonstrates how Alice and Bob can create the same shared secret with ECDH.
- `hashing.py` — compares SHA-256 hashes and demonstrates HMAC message verification.

## Requirements

- Python 3
- The `cryptography` package

Install the package with:

```bash
python -m pip install cryptography
```

## Run an exercise

Run a script from the project directory, for example:

```bash
python hashing.py
```

Replace `hashing.py` with the name of another exercise to run it.

## Note

These scripts are for learning and demonstration only. They print generated keys and secrets, so do not use them with real or sensitive data.