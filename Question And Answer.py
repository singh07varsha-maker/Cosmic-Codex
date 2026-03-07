#type:ignore
#start quizx
print("Hello , I am Dhruv and I will ask you a few questions and you will need to answer them...")
print("In this game ther will be 10 questions ...")
print("Every correct answer has +10 score and every wrong answer has a -5 score...")
print("So, Step 1, we will need to make a report of yours.")
name=str(input("Enter your name:"))
age=int(input("Please, enter your age (in Integer):"))
print("So,here is your first question")
SCORE=0
#==================================INTRODUCTION===================================================
Question1=int(input("Enter the number of seconds in an hour:"))
if Question1==3600 or "3600s":
    print("Hmmm... Correct!!")
    A1=SCORE+10
else:
    print("uh-uh , its 3600 seconds as , 1 hour contains 60 minutes and 1 min contains 60 seconds... so there are 60 x 60 = 3600 seconds in an hour")
    A1=SCORE-5
#====================================Question 1==========================================================================================================
Question2=str(input("What is the capital of India:"))
if Question2=="New Delhi" or "new Delhi" or "new delhi":
    print("hmmm... the Answer is correct!!")
    A2=SCORE+10
else:
    print("Nice try, Better luck next time")
    A2=SCORE-5
#=====================================Question 2================================================================================================================
Question3=float(input("If a man runs with a speed of 12km/h , what time will he take to cover 120 km if he travells in a straight line at constant speed? (Answer in houres)"))
if Question3==10:
    print("oh, CORRECT!! Awesome ...")
    A3=SCORE+10
else:
    print("Read it again , its 10 hours as 120/12 = 10")
    A3=SCORE-5
#====================================Question 3======================================================================================================================================
Question4=input("In JavaScript, what is the Symbol of AND?")
if Question4=="&&" :
    print("oh , Brilliant an a star✨")
    A4=SCORE+10
else:
    print("oh ... no problem , the symbol for AND in JavaScript is '&&'")
    A4=SCORE-5
#=========================================Question4====================================================================================================================================================
Question5=int(input("Enter the number of states in India:"))
if Question5==28:
    print("oh ... You have a very GK, CORRECT !!")
    A5=SCORE+10
else:
    print("hmmm ... not very good GK students , are we?")
    A5=SCORE-5
#====================================Question5================================================================
Question6=int(input("What is the square of 15:"))
if Question6==225:
    print("Oh good at Maths... Correct")
    A6=SCORE+10
else:
    print("Hmmm... Multiply it again , its 225 , better luck next time...")
    A6=SCORE-5
#==================================Question 6=========================================================
Question7=int(input("If a person runs at a speed of 10km/h what distance will he cover in 10 hours? (ANSWER IN METERS)"))
if Question7==100000:
    print("answer is correct...")
    A7=SCORE+10
else:
    print("The answer is wrong... but trust in yourself")
    A7=SCORE-5
#===========================================Question 7=================================================
Question8=int(input("Enter the number if UTs in India:"))
if Question8==8:
    print("Answer is correct  , you are a really good student of GK")
    A8=SCORE+10
else:
    print("hmmm , not so good student pof GK , are we?")
    A8=SCORE-5
#=============================================Question8=================================================
Question9=input("Enter the Economic capital of India:")
if Question9=="Mumbai" or "mumbai" or "Bambai":
    print("OH! the answer is correct !!")
    A9=SCORE+10
else:
    print("uh-uh , its Mumbai")
    A9=SCORE-5
#===========================================Question9=====================================================
Question10=int(input("What is the smallest PRIME number:"))
if Question10==2:
    print("the answer is correct!!!")
    A10=SCORE+10
else:
    print("The answer is incorrect")
    A10=SCORE-5
#=============================================Question10========================================================
Choise=input("Want your Score?")
if Choise=="YES" or "Yes" or "yes":
    print("okay then ready?")
    print("====== Your Report======")
    print("Name:" , name)
    print("Age:", age)
    final_Score= A1+A2+A3+A4+A5+A6+A7+A8+A9+A10
    print("Score:" ,final_Score)
    print("oh ... I hope you Enjoyed ... BYE BYE")
else:
    print("oh ... I hope you Enjoyed ... BYE BYE")
#=======================================OUTRO===========================================================================
PEDMAS=input("hey... do you  know about  PEDMAAS rule in  Maths?")
print("say Yes/No")
if PEDMAS=="No":
    print("P is for PERENTHESIS")
    print("E is  for EXPONENNTS")
    print("D is for DIVISION")
    print("M is for MULTIPLICATION")
    print("A is for ADDITION")
    print("S is for SUBSTRACTION")
elif PEDMAS=="Yes":
    print("oh-... excellent:)")
else:
    print("invalid input")
#=========================================P.E.D.M.A.S.=================================================
