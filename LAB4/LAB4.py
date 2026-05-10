def encryption (text,key):
    cipher_text=" "
    
    for ch in text:
        if ch.isalpha():
            if (ch.isupper()):
                start= ord ('A')
            
            else :
                 start= ord ('a')

            shift=(ord(ch)-start+key)%26

            

            cipher_text+=chr (start+shift)
        else:
            cipher_text+=ch    

    return cipher_text     

def decryption (text, key):
    
    return encryption(text,-key)


plain_text=str (input("Enter Plain Text:"))
key1=int (input("Enter key value:"))
encrypted_text=encryption(plain_text,key1)
decrypted_text=decryption(encrypted_text,key1)
print("Encrypted Text:",encrypted_text)
print("Decrypted Text:",decrypted_text)


