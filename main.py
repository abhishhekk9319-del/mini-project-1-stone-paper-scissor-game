import random

rand_no = random.randint(1,3)

def game_win (user,computer):
    if user == computer:
        return None
    # stone vs paper
    if user == "s" and computer == "p":
        return False
    if user == "p" and computer == "s":
        return True
    # paper vs scissor
    if user == "p" and computer == "sc":
        return False
    if user == "sc" and computer == "p":
        return True
    # stone vs scissor
    if user == "sc" and computer == "s":
        return False
    if user == "s" and computer == "sc":
        return True



print("computer turn: snake(s), paper(p), scissor(sc)")
if rand_no is 1:
    computer = "s"
elif rand_no is 2:
    computer = "p"    
else:
    computer = "sc"


user = input("your turn: stone(s), paper(p), scissor(sc): ").lower()

result = game_win(user,computer)
print(f"n\you chose: {user}")
print(f"n\computer chose: {computer}")

if result is None:
    print("Its a Draw!")
elif result:
    print("you win")

else:
    print("you lose!")









