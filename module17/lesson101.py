from itertools import product

outcomes = list(product(["H","T"], repeat=3))
X = [sum(1 for flip in o if flip=="H") for o in outcomes]

pmf = {i: X.count(i)/len(X) for i in range(4)}
cdf = {i: sum(pmf[j] for j in range(i+1)) for i in range(4)}

print("PMF:", pmf)
print("CDF:", cdf)
