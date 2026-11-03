from secret_data import secret_number
from math import sqrt
Epsilon = 0.01
half_of_thesecret_number = secret_number / 2
guesses = 0
guess = half_of_thesecret_number
while abs(guess**2 - secret_number) >= Epsilon:
    guess = guess - ((guess**2 - secret_number) / (2 * guess))
    guesses += 1
print(f"Guesses: {guesses}")
print(f"my guess: {guess} , actual: {sqrt(secret_number)}")
