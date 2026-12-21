import random

# 1. randint() - Random integer (both limits included)
num = random.randint(10, 20)
print("randint:", num)

# 2. randrange() - Random integer (end excluded)
ran_range = random.randrange(10, 20)
print("randrange:", ran_range)

# 3. shuffle() - Shuffles a list in place
li = [1, 8, 9, 2, 3]
random.shuffle(li)
print("shuffle:", li)

# 4. uniform() - Random float between two numbers
a = random.uniform(1, 3)
print("uniform:", a)

# 5. random() - Random float between 0 and 1 (1 excluded)
print("random:", random.random())

# 6. choice() - Selects one random element
li = [10, 20, 30, 40]
print("choice:", random.choice(li))

# 7. choices() - Selects multiple elements (duplicates allowed)
li = [10, 20, 30, 40]
print("choices:", random.choices(li, k=3))

# 8. sample() - Selects multiple unique elements
li = [10, 20, 30, 40]
print("sample:", random.sample(li, 3))

# 9. seed() - Makes random results reproducible
random.seed(10)
print("seed:", random.randint(1, 100))

# 10. gauss() - Random number from a normal distribution
# Parameters: mean=0, standard deviation=1
print("gauss:", random.gauss(0, 1))
