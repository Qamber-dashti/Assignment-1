blnc= 150
GB= 8.0
sms= 1000
print( " Welcome to SIM CUSTOMER CARE  ")
print(" Mobile Balance: 1 ")
print( " for Recharge : 2 ")
print(" SMS: 3")
print( " GB : 4")

select=int(input( " click a number : "))
if select== 1:
    print(" your SIM balance are : ",blnc,"Rs") 
if select==2 :
    recharge= int(input(" enter the amount of recharge :"))
    blnc+= recharge
    print(" Recharge successful! your Current  balance is : ",blnc,"Rs")
if select==3:
    print(" you have ",sms," remaing sms")
if select==4:
    print(" you have " ,GB,  "data")


