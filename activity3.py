#take marks as input from user
print("enter marks obtained in 4 subjects:")
math = int(input("math:"))
english = int(input("english:"))
science = int(input("science:"))
hindi = int(input("hindi:"))

#lets calculate the percenage of marks
sum =math + english+science+hindi
print("sum of all subject")
perc = (sum/400)*100

print(end="persentage Mark = ")
print(perc)