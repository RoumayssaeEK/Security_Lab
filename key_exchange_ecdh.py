
from cryptography.hazmat.primitives.asymmetric import ec

# 1. Generate Alice's private and public keys
alice_private_key = ec.generate_private_key(ec.SECP256R1())
alice_public_key = alice_private_key.public_key()

# 2. Generate Bob's private and public keys
bob_private_key = ec.generate_private_key(ec.SECP256R1())
bob_public_key = bob_private_key.public_key()

print("Alice's private key:", alice_private_key.private_numbers().private_value)
print("Alice's public key:", alice_public_key.public_numbers())

print("\nBob's private key:", bob_private_key.private_numbers().private_value)
print("Bob's public key:", bob_public_key.public_numbers())

# 3. Alice computes the shared secret using her private key and Bob's public key
alice_shared_secret = alice_private_key.exchange(
    ec.ECDH(),
    bob_public_key
)

# 4. Bob computes the shared secret using his private key and Alice's public key
bob_shared_secret = bob_private_key.exchange(
    ec.ECDH(),
    alice_public_key
)

# 5. Display the shared secrets
print("\nAlice's shared secret:", alice_shared_secret.hex())
print("Bob's shared secret:", bob_shared_secret.hex())

# 6. Verify that both shared secrets are identical
if alice_shared_secret == bob_shared_secret:
    print("\nECDH key exchange: SUCCESS")
    print("Alice and Bob have derived the same shared secret!")
else:
    print("\nECDH key exchange: FAILED")
