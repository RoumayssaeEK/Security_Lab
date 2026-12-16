
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization

# Function to display keys
def display_keys(private_key, public_key, name):
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    print(f"\n{name} - Private Key:")
    print(private_pem.decode())

    print(f"{name} - Public Key:")
    print(public_pem.decode())

private_key1 = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)
public_key1 = private_key1.public_key()

display_keys(private_key1, public_key1, "Key Pair 1")

message = b"Hello, this is my original signed message!"
print(f"\nOriginal Message: {message.decode()}")

#Sign the message using the first private key
signature1 = private_key1.sign(
    message,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)
print(f"Signature 1: {signature1.hex()}")


# Verify the signature using the first public key
try:
    public_key1.verify(
        signature1,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Signature 1 is valid.")
except Exception as e:
    print("Signature 1 is invalid.")


#  Generate the second RSA key pair
private_key2 = rsa.generate_private_key(
    public_exponent=65537,      
    key_size=2048,
)
public_key2 = private_key2.public_key()
display_keys(private_key2, public_key2, "Key Pair 2")

# Sign the same message using the second private key
signature2 = private_key2.sign(
    message,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)
print(f"Signature 2: {signature2.hex()}")

# Verify the signature using the FIRST public key (should fail)
try:
    public_key1.verify(
        signature2,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Signature 2 is valid with Public Key 1 (unexpected).")
except Exception as e:
    print("Signature 2 is invalid with Public Key 1 (expected).")