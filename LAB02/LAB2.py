alpha=['a','b','c','d','e','f','g','h','i','j','k','l','m','n',
       'o','p','q','r','s','t','u','v','w','x','y','z'
       
       ]

print("Input:")
print (alpha)

list_int=[]
alpha2=[]

alpha = list(map(ord, alpha))

alpha2 =[]
for i in range (len (alpha)):
    alpha2.append(alpha[i]-32)

for i in range(len (alpha2)):
    alpha2[i] =chr (alpha2[i])
print("Output:")
print(alpha2)

