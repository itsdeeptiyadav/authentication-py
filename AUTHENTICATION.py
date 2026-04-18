

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import base64


users = {
    "admin": hashlib.sha256("secure123".encode()).hexdigest()
}


key = get_random_bytes(16)



def hash_pass(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()


def check_login(user, pwd):
    if user not in users:
        print("Access Denied ")
        return False

    if users[user] != hash_pass(pwd):
        print("Wrong Password ")
        return False

    print("Login Successful ")
    return True



def encrypt(msg):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(msg.encode())

    
    final_data = cipher.nonce + ciphertext
    return base64.b64encode(final_data).decode()



def decrypt(enc_msg):
    data = base64.b64decode(enc_msg)

    nonce = data[:16]
    ciphertext = data[16:]

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    original = cipher.decrypt(ciphertext)

    return original.decode()



def demo(data):
    print("\nOriginal Data :", data)

    encrypted = encrypt(data)
    print("Encrypted Data:", encrypted)

    decrypted = decrypt(encrypted)
    print("Decrypted Data:", decrypted)



def main():
    print("---- Smart Infrastructure System ----\n")

    user = input("Enter username: ")
    pwd = input("Enter password: ")

    if not check_login(user, pwd):
        print("\nSystem Locked ")
        return

    
    sensor_data = "Bridge Load Status: SAFE"

    demo(sensor_data)



if __name__ == "__main__":
    main()