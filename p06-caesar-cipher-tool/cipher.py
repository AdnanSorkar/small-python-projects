def displayMenu():
    
    print("\nCaesar Cipher Tool Menu:\n")
    return"1. Encrypt text\n2. Decrypt text\n3. Exit"


def encrypt(msg, key):
    totalDecVal = ""

    for k in msg:
        if k.isupper():
            number = ord(k) - 65
            newNumber = (number + key) % 26
            decVal = chr(newNumber + 65)

        elif k.islower():
            number = ord(k) - 97
            newNumber = (number + key) % 26
            decVal = chr(newNumber + 97)

        else:
            decVal = k

        totalDecVal += decVal

    return totalDecVal
    
    
def decrypt(msg, key):
    print(msg, key)