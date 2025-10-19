#taking total amount as input from user
amount = int(input("please enter amount for withdraw"))

#calculate the number of the notes of different domination 
note1 = amount//100
note2 = (amount%100)//50
note3 = ((amount%100)%50)//10

print("notes of 100 rupee",note1)
print("notes of 50 rupee",note2)
print("notes of 10 rupee",note3)
