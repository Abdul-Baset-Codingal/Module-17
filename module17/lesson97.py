import random

# Balls in the bag
balls = ["Red"]*3 + ["Blue"]*4 + ["Green"]*5

# Simulation of single pick
pick = random.choice(balls)
print("Random Pick:", pick)

# Simulation of two picks without replacement
pick_two = random.sample(balls, 2)
print("Two Picks without replacement:", pick_two)

# Simulation of two picks with replacement
pick_one = random.choice(balls)
pick_two = random.choice(balls)
print("Two Picks with replacement:", pick_one, pick_two)
