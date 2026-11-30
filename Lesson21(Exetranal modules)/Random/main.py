import random # library for random choises(and numbers)

# generating random number
number = random.randint(1, 100) # randint - random integer

print(number)



# choising random option
menu = ["Xengel", "Kebab", "Pizza", "Chicken", "Burger"]

dish = random.choice(menu) # randomly choosing element from iterable object
print(f"Today' dish: {dish}")



# shuffling the iterable object
playlist = ["Song1", "Song2", "Song3", "Song4", "Song5"]

random.shuffle(playlist) # changing the list itself, doesnt return anything
print(playlist)



# getting sample(unique) objects
students = ["Muradkhan", "Ali", "Zaur", "Mamed", "Fuad"]

winners = random.sample(students, 2)

print(winners)


