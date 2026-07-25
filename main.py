print("----------------")
print("---CALCULATOR---")
print("----------------")
print("Type the respective number for the operation:")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Exit")
choice = int(input("Choose an operation: "))
print("You selected:", choice)
if (choice==1):
    fn=int(input("Enter the first number:"))
    sn=int(input("Enter the second number:"))
    print("Result:",fn+sn)
elif(choice==2):
    fn=int(input("Enter the first number:"))
    sn=int(input("Enter the second number:"))
    print("Result:",fn-sn)
elif(choice==3):
    fn=int(input("Enter the first number:"))
    sn=int(input("Enter the second number:"))
    print("Result:",fn*sn)
elif(choice==4):
    fn=int(input("Enter the first number:"))
    sn=int(input("Enter the second number:"))
    print("Result:",fn/sn)
else:
    print("exit")

