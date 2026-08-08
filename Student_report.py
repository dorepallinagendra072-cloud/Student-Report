name = input("Enter Student name:")
roll_no = input("Enter Roll Number:")

mark1 = int(input("Enter markes for Subject 1:"))
mark2 = int(input("Enter markes for Subject 2:"))
mark3 = int(input("Enter markes for Subject 3:"))

total = mark1+mark2+ mark3

avarage = total / 3

if mark1 >=35 and mark2 >= 35 and mark3 >=35:

     result = "PASS"
else:
     result = "FAILE"

print("\n-------Student Report------")
print("Student name : ",name)
print("Roll Number  : ",roll_no)
print("Subject 1    : ",mark1) 
print("Subject 2    : ",mark2) 
print("Subject 3    : ",mark3)     
print("Total Marks  : ",total)
print("Avarage      : ",avarage)
print("Result       : ",result)
    