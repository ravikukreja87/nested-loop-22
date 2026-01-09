input_of_user=input("Enter any string : ")

correcter=input("Enter any correcter : ")

i=0

count=0
while i < len(input_of_user):
    if input_of_user[i]==correcter:
        count=count+1
    i=i+1

print("total times = ",count )
