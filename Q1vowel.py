def Chkvowel(ch):
    
        if ch in "aeiouAEIOU":
            return True
        else:
            return False
        
def main():
    print("enter number:")
    value=input()
    
    ret=Chkvowel(value)
    if ret==True:
        print("It is vowel")
    else:
        print("It is constant")
    


if __name__=="__main__":
    main()






