def Addition(no1,no2):
    ans=0
    ans=no1 + no2
    return ans

def Sutraction(no1,no2):
    ans1=0
    ans1=no1 - no2
    return ans1


def Multplication(no1,no2):
    ans2=0
    ans2=no1 * no2
    return ans2

def Division(no1,no2):
    ans3=0
    ans3=no1 / no2
    return ans3


    

def main():
    print("Enter first number:")
    value1=int(input())

    print("Enter second number:")
    value2=int(input())
    
    ret=Addition(value1,value2)
    ret1=Multplication(value1,value2)
    ret2=Division(value1,value2)
    ret3=Sutraction(value1,value2)


    print("Addition is :",ret)
    print("Subbtraction is :",ret1)
    print("Multiplication is :",ret2)
    print("Division is :",ret3)

if __name__=="__main__":
    main()