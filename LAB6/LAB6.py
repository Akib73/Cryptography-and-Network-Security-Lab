import random

def Lachman(n,test):

    if n<2:
        return "Not Prime"
    
    
    if n %2==0:
        return "Not Prime"
    
    for i in  range (test):
        print("Test Number:",i+1,"\n")
        power=(n-1)//2
        a=random.randint(2,n-2)
        print ("Random Number is:",a,"\n")
        
        result = pow (a,power,n)
        
        if (result !=1 and result!=n-1 ):
            print ("In this test it is a Composit Number \n")
            return "Composit Number"
        else:
            print("It is a Probably Prime Number in this Test \n")

    return "It is a Probably Prime Number"

number=int (input ("Enter Number:"))
text= int (input ("Test Number:"))

Output=Lachman(number,text)
print("Final Result:",Output)
    
    