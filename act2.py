# Takeing total amount as import from user
Amount =int(input("please Enter Amount for withdraw :"))

# calculating the number of notes of different denominiter
note_1 = Amount//100
note_2 = (Amount%100)//50
note_3 = ((Amount%100)%50)//10


print("notes of 100 taka" , note_1)
print("notes of 50 taka" , note_2)
print("notes of 10 taka" , note_3)
