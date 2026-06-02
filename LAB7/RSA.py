import math

p=int (input ("Enter 1st Prime  number:"))

q= int (input ("Enter 2nd prime number:"))

n=p*q

phi=(p-1) * (q-1)

def calculate_e (phi):
    for e  in range(2,phi):
            if math.gcd(e,phi)==1:
                  return e


def  calculate_d (e,phi):
      for d in range(1,phi):
            if (d*e)%phi==1:
                  return d

e=int (calculate_e(phi))
d=int (calculate_d(e,phi))

m=int (input("Enter Message (Intiger)"))

print("Original Massage:",m)

c=int (pow(m,e,n))

print ("Encrypted Massaege:",c)

d1=int (pow (c,d,n))

print("After Decryption:",d1)
