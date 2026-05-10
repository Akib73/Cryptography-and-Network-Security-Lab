def prime_number(temp):
    prime_temp=[True] * (temp+1)
    prime_temp[0]=False
    prime_temp[1]=False

    for i in range(2, int (temp**0.5)+1):
        for j in range(i*i,temp+1,i):
            prime_temp[j]=False
      
    prime_temp2=[]  
    for i in range(2,temp+1):
        if prime_temp[i]:
            prime_temp2.append(i)
    
    return prime_temp2

n= int (input("Enter Size:"))
result=prime_number(n)

for i in range (len(result)):
    print("Index",i,"Value",result[i])
        
        