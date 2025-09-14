import random

shirts = ["Red"]*3 + ["Blue"]*2 + ["White"]*1
trials = 10000
count_AandB = 0

for _ in range(trials):
    pick1, pick2 = random.sample(shirts, 2)  # pick without replacement
    
    if pick1 == "Red" and pick2 == "Blue":
        count_AandB += 1

print("Simulated P(A ∩ B) ~", count_AandB/trials)
