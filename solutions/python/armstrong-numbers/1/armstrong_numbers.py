def order(number):
    return len(str(number))
        
def is_armstrong_number(number):
    pro=order(number)
    if pro==1:
        return True
    else:
        temp=str(number)
        total=0
        for i in temp:
            total= int(i)**pro + total 
        if total==number:
            return True
        else:
            return False
        

    
   
     
    
        
    
