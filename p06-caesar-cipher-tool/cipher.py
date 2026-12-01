def displayMenu():
    
    print("\nCaesar Cipher Tool Menu:\n")
    return"1. Encrypt text\n2. Decrypt text\n3. Exit"


def valMsg(msg):
    for word in msg.split():
        if not word.isalpha():
            return False
    return True


def encrypt(msg, key):
    totalDecVal = ""

    for k in msg:
        number = ord(k) - 65
        newNumber = (number + key) % 26
        decVal = chr(newNumber + 65)
        totalDecVal += decVal

    return totalDecVal
    
    
def decrypt(msg, key):
    print(msg, key)