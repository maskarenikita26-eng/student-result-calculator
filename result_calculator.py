name= input("Enter student name:")

m= int(input("Enter marks 1:"))
m= int(input("Enter marks 2:"))
m= int(input("Enter marks 3:"))
m= int(input("Enter marks 4:"))
m= int(input("Enter marks 5:"))

total= m1+m2+m3+m4+m5
percentage= total/5

print("Student Name:",name)
print("Total Marks:",marks)
print("Percentage:",percentage)

if percentage>=75:
  print("Grade:A")
elif percentage>=60:
  print("Grade:B")
elif percentage>=40:
  print("Grade:C")
else:
  print("Fail")
