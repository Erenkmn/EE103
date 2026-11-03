from secret_data import secret_number

epsilon = 0.01
step = 0.001
guess = 0.0
num_guesses = 0

while abs(guess**2 - secret_number) >= epsilon and guess**2 <= secret_number:
    guess += step
    num_guesses += 1

print(f"Guesses: {num_guesses}")

if abs(guess**2 - secret_number) >= epsilon:
    print(f"{secret_number} is not a perfect square")
else:
    print(f"{secret_number} : {guess}")