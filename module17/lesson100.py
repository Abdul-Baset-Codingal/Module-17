import random

# Roll 2 dice
trials = 10000
sum7 = both_even = 0

for _ in range(trials):
    d1 = random.randint(1,6)
    d2 = random.randint(1,6)
    
    if d1 + d2 == 7: sum7 += 1
    if d1%2==0 and d2%2==0: both_even += 1

print("P(sum=7) ~", sum7/trials)
print("P(both even) ~", both_even/trials)
