print("A dice will be rolled, and if correctly solve the calculation, you win.")
while True:
    import random
    dice = random.randint(1,68)
    print("Rolling the dice.....\n the number is ",dice)
    if dice == 1:
        user = int(input("What is the floor of 6.13?   "))
        import math
        if user == math.floor(6.13):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")    
    elif dice == 2:
        user = int(input("What is the factorial of 4?   "))
        import math
        if user == math.factorial(4):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")
    elif dice == 3:
        user = int(input("What is the ceil of 3.72?   "))
        import math
        if user == math.ceil(3.72):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")
    elif dice == 4:
        user = int(input("What is the factorial of 6?   "))
        import math
        if user == math.factorial(6):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")
    elif dice == 5:
        user = int(input("What is the floor of 8.27?   "))
        import math
        if user == math.floor(8.27):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")
    elif dice == 6:
        user = int(input("What is the ceil of 7.4?   "))
        import math
        if user == math.ceil(7.4):
            print("Correct!")
        elif user == 123:
            break
        else:
            print("Wrong")
    else :
        print("Malfunctioning")        
     
        

