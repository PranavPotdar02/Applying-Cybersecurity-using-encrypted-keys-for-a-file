from cryptography.fernet import Fernet
import os

# --- Step 1: Generate a key ---
# This key is what you will use to encrypt and decrypt your file.
# You must keep this key secret and secure.
key = Fernet.generate_key()
cipher_suite = Fernet(key)

# --- Step 2: Encrypt a file ---
def encrypt_file(file_path, output_path):
    with open(file_path, 'rb') as f:
        plaintext = f.read()
    ciphertext = cipher_suite.encrypt(plaintext)
    with open(output_path, 'wb') as f:
        f.write(ciphertext)
    print(f"File encrypted and saved to {output_path}")

# --- Step 3: Decrypt a file ---
def decrypt_file(encrypted_file_path, output_path):
    with open(encrypted_file_path, 'rb') as f:
        ciphertext = f.read()
    plaintext = cipher_suite.decrypt(ciphertext)
    with open(output_path, 'wb') as f:
        f.write(plaintext)
    print(f"File decrypted and saved to {output_path}")

# --- Example Usage ---
# Create a dummy file to encrypt
with open('test.txt', 'w') as f:
    f.write('This is a test message to be encrypted.')

# Encrypt the file
encrypt_file('test.txt', 'encrypted_test.txt')

# Decrypt the file
decrypt_file('encrypted_test.txt', 'decrypted_test.txt')

# Print the key to show it works, but in a real-world scenario,
# this key should be managed securely and not printed.
print(f"Your encryption key is: {key.decode()}")