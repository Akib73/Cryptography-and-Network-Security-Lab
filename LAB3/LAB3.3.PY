import random
plain="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
plain_s="abcdefghijklmnopqrstuvwxyz"
b=list(plain)
c=list(plain_s)
random.shuffle(b) 
random.shuffle(c)

b="".join(b)
c="".join(c)
I=input("Enter Text:")
encrypted_text=""
for i in I :
    if i.isupper():
        if i in plain:
            index=plain.index(i)
            encrypted_text+=b[index]
    elif  i.islower():
        if i in plain_s:
            index=plain_s.index(i)
            encrypted_text+=c[index]
    else:
        encrypted_text+=i

print("Encrypted text:",encrypted_text)

decrypted_text=""

for i in encrypted_text :
    if i.isupper():
        if i in b:
            index=b.index(i)
            decrypted_text+=plain[index]
    elif  i.islower():
        if i in c:
            index=c.index(i)
            decrypted_text+=plain_s[index]
    else:
        decrypted_text+=i

print("decrypted text:",decrypted_text)

