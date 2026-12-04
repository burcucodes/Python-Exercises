# Project 2: Age Check

#Ask the user for their age
age=int(input("Lutfen yasinizi giriniz!:"))

#Check if the user is an adult
if age<18 :
    print("You are not an adult")

else :
    print("You are an adult") 

#Ask for birth year 
birth_year=int(input("What is your birth year?"))

#Calculate the age
age=2025-birth_year   
print(age)                  