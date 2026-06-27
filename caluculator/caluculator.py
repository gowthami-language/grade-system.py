while True:
    number1=float(input("enter first number:"))
    number2=float(input("enter second number:"))
    print("select the operations you want to perform")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    print("5. exit")
    choice=int(input("enter your choice(1/2/3/4/5):"))
    if choice==5:
        print("exiting the caluculator.goodbye!")
        break
    elif choice==1:
        result=number1+number2
        print("the addition of given two numbers is:",result)
    elif choice==2:
        result=number1-number2
        print("the subtraction of given two numbers is:",result)
    elif choice==3:
        result=number1*number2
        print("the multiplication of given to numbers is:",result)
    elif choice==4:
        result=number1/number2
        print("the division of given two numbers is:",result)
else:
    print("invalid operation")