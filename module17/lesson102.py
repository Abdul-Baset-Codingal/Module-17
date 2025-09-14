import pandas as pd
import numpy as np

# Simulate Puppies Dataset
np.random.seed(0)
puppy_weights = np.random.normal(loc=5, scale=1, size=100)  # mean 5kg, sd 1kg
df = pd.DataFrame({"Weight": puppy_weights})

# Population statistics
pop_mean = df["Weight"].mean()
pop_std = df["Weight"].std()
print("Population Mean:", pop_mean)
print("Population Std Dev:", pop_std)

# Random samples
sample_sizes = [5, 10, 20]
for size in sample_sizes:
    sample = df["Weight"].sample(size)
    print(f"\nSample size {size}:")
    print("Sample Mean:", sample.mean())
    print("Sample Std Dev:", sample.std())
