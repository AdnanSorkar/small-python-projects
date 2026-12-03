def displayMenu():
    
    print("\nCaesar Cipher Tool Menu:\n")
    return "1. Encrypt text\n2. Decrypt text\n3. Exit"


def encrypt(msg, key):
    totalDecVal = ""

    for k in msg:
        if k.isupper():
            num = ord(k) - 65
            newNum = (num + key) % 26
            decVal = chr(newNum + 65)
        elif k.islower():
            num = ord(k) - 97
            newNum = (num + key) % 26
            decVal = chr(newNum + 97)
        else:
            decVal = k
        totalDecVal += decVal

    return totalDecVal
    
    

def decrypt(msg, key):
    totalDecVal = ""

    for k in msg:
        if k.isupper():
            num = ord(k) - 65
            newNum = (num - key) % 26
            decVal = chr(newNum + 65)
        elif k.islower():
            num = ord(k) - 97
            newNum = (num - key) % 26
            decVal = chr(newNum + 97)
        else:
            decVal = k
        totalDecVal += decVal

    return totalDecVal
