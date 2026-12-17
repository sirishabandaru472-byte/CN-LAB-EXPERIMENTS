n=int(input("Enter two digit number:"))
if n<10 or n>99:
      print("unlucky number")
else:
    first_digit=n//10
    second_digit=n%10


    if n%9==0 or first_digit==9 or second_digit==9:
        print("lucky number")
    else:
        print("unlucky number")
     
      
