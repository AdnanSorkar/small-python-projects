def displayMenu():
    
    print("\nCaesar Cipher Tool Menu:\n")
    return"1. Encrypt text\n2. Decrypt text\n3. Exit"


def valMsg(msg):
    for word in msg.split():
        if not word.isalpha():
            return False
    return True


def encrypt(msg, key):
    
        
    
def decrypt(msg, key):
    print(msg, key)