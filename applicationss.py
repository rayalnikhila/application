#Application
#BMI
'''while True:
    weight=float(input("enter your weight"))
    height=float(input("Enter your height"))
    BMI=weight/(height**2)
    if BMI==18.5:
        print("Healthy weight")
    elif BMI>=18.5 and BMI<=24.5:
        print("Normal weight")
    elif BMI>=24.5 and BMI<=29.5:
        print("Over weight")
    else:
        print("obesity")'''


#Railway Ticket:
'''1)
while True:
    Ticket=1000
    gender=input()
    age=int(input())
    if gender=="male":
        if age>60:
            dicount=1000*0.7
            print("discount")
        else:
            print(Ticket)
    if gender=="female":
        if age>60:
            discount=1000*0.5
            print("discount")
        else:
            d=1000*0.7
            print(d)'''
'''2)
while True:
    ticket=1000
    gender=input("enter the gender")
    age=int(input("enter the age"))
    if gender=="m":
        if age>=60:
            print("senior citizen")
            ticket=ticket-30/100*ticket
            print(ticket)
        elif age<60:
            print("normal citizen")
            print(ticket)
    elif gender=="f":
        if age>=60:
            print("senior citizen")
            ticket=ticket-50/100*ticket
            print(ticket)
        elif age<60:
            print("senior citizen")
            ticket=ticket-50/100*ticket
            print(ticket)'''


#Attendence report:
'''students=int(input("enter no.of students"))
p=0
a=0
for i in range(1,students+1):
     c=input(f"enter the student attendences {i}")
     if c=="p":
         p+=1
     elif c=="a":
         a+=1
print("Attendence Report..................")
print("Total Students",students)
print("Total Presentence",p)
print("Total Absentance",a)'''
           





        
    
        
            
        
   
    
    
            
    
