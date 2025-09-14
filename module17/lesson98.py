import random

# Balls in the bag
balls = ["Red"]*4 + ["Blue"]*3 + ["Green"]*5
N = len(balls)

# Experimental probability
trials = 10000
count_A = count_B = count_AorB = count_AandB = 0

for _ in range(trials):
    pick = random.choice(balls)
    
    A = (pick == "Red")  # Event A
    B = (pick == "Blue") # Event B
    
    if A: count_A += 1
    if B: count_B += 1
    if A or B: count_AorB += 1
    if A and B: count_AandB += 1

print("P(A) ~", count_A/trials)
print("P(B) ~", count_B/trials)
print("P(A ∪ B) ~", count_AorB/trials)
print("P(A ∩ B) ~", count_AandB/trials)
