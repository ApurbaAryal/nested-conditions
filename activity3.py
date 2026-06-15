print("select your ride")
print("1. Bike")
print("2. Car")
choice = int( input("Enter your choice: ") )
if ( choice ==1):
    print(" what type of bike")
    print("1.Scooty\n")
    print("2.Scooter\n")
    choice2=int(input("Enter your choice: "))
    if choice2==1:
        print("you have selected scooty")
    else:
        print("you have selected scooter")
   
elif ( choice ==2):
    print(" what type of car")
    print("1.Sedan\n")
    print("2.SUV\n")
    choice2=int(input("Enter your choice: "))
    if choice2==1:
        print("you have selected sedan")
    else:
        print("you have selected SUV")
else:
    print("invalid choice")     
