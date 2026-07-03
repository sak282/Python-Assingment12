def Factors(no):
    for i in range(1,no+1):
        if no % i==0:
             print(i)
        
def main():
    print("enter number:")
    value=int(input())
    
    
    print("Factors are:")
    Factors(value)
    


if __name__=="__main__":
    main()






