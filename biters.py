biters={}
import art
print(art.logo)
cont="yes"
while cont!="no":
    name=input("enter the name:   ")
    price=int(input("enter your price$  "))
    biters[name]=price
    cont=input("is there any other biters type yes  or no ?  ")
max=""
maxnum=0
for key in biters:
    p=biters[key]
    if  p>maxnum:
        maxnum=p
        max=key
print(f"the winner is {max} with the price {biters[max]}$")
