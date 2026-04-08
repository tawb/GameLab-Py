y=input("what size of pizza do you wnat s,m,l?")
p=0
if  y=='l':
    p=25
elif y=='m':
    p=20
else:
    p=15

pep=input("do you wnat extra pep")
 
if pep=="yes" and  y=="l":
    p+=3

if pep=="yes" and  y=="m":
    p+=2

ch=input("do you wnat extra chese")
if ch=="yes":
    p+=1
print(f"the totlal price is :{p}")