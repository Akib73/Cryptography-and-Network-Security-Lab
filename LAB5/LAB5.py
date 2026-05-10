def encryption (text, key):
    cipher_text=""
    for i in range (key):
        for j in range (i,len(text),key):
            cipher_text+=text[j]
    return cipher_text 


def decryption (text, key):
    row_count=(len(text)+key-1)//key
    plain_text=[""]*row_count

    index=0
    for i in range (key):
        for j in range (i,len(text),key):
            plain_text[j//key]+= text[index]
            index+=1
    return "".join(plain_text)

plain=input("Enter Text:")
key=int (input("Enter key Value:"))
encrypted_text=encryption(plain,key)
decrypted_text=decryption(encrypted_text,key)
print("Encrypted Text:",encrypted_text)
print("Decrypted Text:",decrypted_text)