from secret_data import secret_year

guess = 0
counter = 0
while guess != secret_year:
    guess = int(input("Guess the year:"))
    counter += 1
    if guess != secret_year:
        print(False)
print(True)
print(f"You have tried {counter} times")
