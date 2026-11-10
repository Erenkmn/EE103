"""
guess and check is a simple algorithm that can be used to solve problems by trying out different possibilities until a solution is found. It is often used when the solution space is small or when there are no efficient algorithms available for the problem at hand.
aproximation is a technique used to find an approximate solution to a problem when an exact solution is not feasible or practical. It involves making educated guesses or using heuristics to arrive at a solution that is close enough to the desired result.
bisection search is a divide-and-conquer algorithm that can be used to find the root of a function or to search for a specific value in a sorted list. It works by repeatedly dividing the search interval in half and checking which half contains the desired value, until the value is found or the interval is reduced to a sufficiently small size.
"""

def guess_and_check(target):
    for guess in range(10**(len(str(target))+1)):
        if guess == target**2:
            return guess


def approximation(target, epsilon):
    guess = 0.0
    while abs(guess**2 - target) >= epsilon:
        guess += epsilon
    return guess


def bisection_search(target, epsilon, low, high):
    while low <= high:
        mid = (low + high) / 2
        if abs(mid**2 - target) < epsilon:
            return mid
        elif mid**2 < target:
            low = mid + epsilon
        else:
            high = mid - epsilon
    return None
    

def is_even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    elif n % 2 == 1:
        return "Odd"
    else:
        return "Unknown"


print(guess_and_check(25))
print(approximation(25, 0.01))
print(bisection_search(25, 0.01, 0, 30))



    





    