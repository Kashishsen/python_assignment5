student={"kunal":80,"rohit":78,"neha":93,"megha":88}
try:

    user_input=input("enter student's name:")

    print(f"{user_input}'s marks:{student[user_input]}")
except KeyError:
    print("student not found")    

               