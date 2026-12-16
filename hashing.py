import hashlib
import hmac

# Original message
message = "Hello, this is my original message!"

print("Original message:", message)

# 1. Hash the original message using SHA-256
original_hash = hashlib.sha256(message.encode()).hexdigest()

print("\nOriginal SHA-256 digest:")
print(original_hash)


# 2. Change one character in the message
modified_message = "Hello, this is my modified message!"

modified_hash = hashlib.sha256(modified_message.encode()).hexdigest()

print("\nModified message:", modified_message)
print("Modified SHA-256 digest:")
print(modified_hash)

if original_hash != modified_hash:
    print("The digests are different: SUCCESS")


# 3. Compute HMAC-SHA256 using a shared secret key
secret_key = b"my_shared_secret_key"

original_hmac = hmac.new(
    secret_key,
    message.encode(),
    hashlib.sha256
).hexdigest()

print("\nOriginal HMAC-SHA256:")
print(original_hmac)


# 4. Simulate an attacker modifying the message
# The attacker changes the message but keeps the original HMAC
attacker_message = "Hello, this is an attacker message!"

print("\nAttacker modified the message:", attacker_message)
print("Original HMAC kept by attacker:", original_hmac)


# 5. Verify the modified message using the original HMAC
modified_hmac = hmac.new(
    secret_key,
    attacker_message.encode(),
    hashlib.sha256
).hexdigest()

if hmac.compare_digest(modified_hmac, original_hmac):
    print("\nHMAC verification: SUCCESS")
else:
    print("\nHMAC verification: FAILED")
    print("The message has been modified!")
