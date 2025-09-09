sub1=int(input("Enter marks in subject 1: "))
sub2=int(input("Enter marks in subject 2: "))
sub3=int(input("Enter marks in subject 3: "))
sub4=int(input("Enter marks in subject 4: "))
sub5=int(input("Enter marks in subject 5: "))
TotalMarks=sub1+sub2+sub3+sub4+sub5
AvgMarks=TotalMarks/5
print("Totak l Marks: ", TotalMarks)
print("Average Marks: ", AvgMarks)
if AvgMarks>=90:
    print("Grade A")
elif AvgMarks>=75:
    print("Grade B")
elif AvgMarks>=50:
    print("Grade C")
else:
    print("Grade F")

