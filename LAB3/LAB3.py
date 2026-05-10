plain="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
sub_B="QWERTYUIOPASDFGHJKLZXCVBNM"

plain_s="abcdefghijklmnopqrstuvwxyz"
sub_s  ="qwertyuiopasdfghjklzxcvbnm"

I=input("Enter Text:")
encrypted_text=""
for i in I :
    if i.isupper():
        if i in plain:
            index=plain.index(i)
            encrypted_text+=sub_B[index]
    elif  i.islower():
        if i in plain_s:
            index=plain_s.index(i)
            encrypted_text+=sub_s[index]
    else:
        encrypted_text+=i

print("Encrypted text:",encrypted_text)

decrypted_text=""

for i in encrypted_text :
    if i.isupper():
        if i in sub_B:
            index=sub_B.index(i)
            decrypted_text+=plain[index]
    elif  i.islower():
        if i in sub_s:
            index=sub_s.index(i)
            decrypted_text+=plain_s[index]
    else:
        decrypted_text+=i

print("decrypted text:",decrypted_text)

