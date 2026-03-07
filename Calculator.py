#type:ignore
#start
no1=float(input("Enter a number:"))
no2=float(input("Enter another number:"))
ans=str(input("Before we move on , first tell me do you know the meaning of modulous(%) , exponent(**) and floor devision(//)?"))
if ans=="yes" or "Yes" or "YES":
    opp=input("enter an arthematic operator(-,+,*,/,**,//,%):")
elif ans=="no" or "NO" or "No":
    print("Mudulous(%) is a function that will return the remainder after devission")
    print("Example: 7/2 will return 1")
    print("Exponent(**) is a built in function that mutiplies the number using power notation")
    print("Example: 2**3 = 2 x 2 x 2 = 8")
    print("The floor devision(//) will return the rounded off quotient after devision")
    print("Example: 7//2 will return 3")
    opp=input("enter an arthematic operator(-,+,*,/,**,//,%):")
#==========================Intro=================================================================================================
#===============================LOGIC==============================================
if opp=="-":
    diff=no1-no2
    print("the difference between those two is:", diff)
elif opp=="+":
    sum=no1+no2
    print("The sum between those two is:", sum)
elif opp=="*":
    pro=no1*no2
    print("the product is:", pro)
elif opp=="**":
    pow=no1**no2
    print("the exponential power is:", pow)
elif opp=="%":
    mod=no1%no2
    print("The remainder of" , no1 , "and", no2 "is:", mod)
elif opp=="/":
    if no1==0:
        print("devission of 0 is not possible")
    else:
        quo=no1/no2
        print("the quotient is:", quo)
elif opp=="//":
    if no1==0:
        print("devission of 0 is not possible")
    else:
        qur=no1//no2
        print("the rounded off quotient is:", quo)
else:
    print("Invalid operator")
#================================================OUTRO===========================================
print("Thanks for using...")
#end