#List comprehensions: 

#TASK 1
""" def take_cube(L):
    Lcik = [i**3 for i in L ]
    Lcikcik = [i for i in Lcik if i % 2 == 0]
    return Lcikcik """

#tASK 2
""" def takecube(L):
    Lcik = [i**3 for i in L if i % 2 == 0]
    return Lcik """

#TASK 3 4
""" def eliminate_integers(L) :
        Lcik = L[:]
        for i in L:
            if type(i) == int :
                Lcik.remove(i)
        return Lcik

def eliminateintegers(L) :
    Lcik = [i for i in L if type(i) != int]
    return Lcik
 """

#Default Arguments: 

#TASK 1
""" def calc_power(base, exp=2):
        return base**exp
 """
#Functions returning functions: 

#Task 2
""" def  make_multiplier(factor):
        def multiply(x):
            return x * factor
        return multiply

    double = make_multiplier(2)
    triple = make_multiplier(3) """

""" def factorials(n):
    total = 1
    for i in range(1,n+1):
        total *= i
    return total
def sumification(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total

def multiply_all(numbers): 
    listy =[factorials(x) for x in numbers ]
    return listy

def sum_all(numbers):
    listy = [sumification(x) for x in numbers]
    return listy

def combine_range(n : int, combiner):
    listy = [x for x in range (1 , n +1)]
    return combiner(listy)
La = ["1","2","3"]
try:
    Ca = sum_all(La)
except:
    for i,j in enumerate(La) :
        La[i] = int(j)
    Ca = sum_all(La)
print(Ca) """

#tryTask2and3
""" def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return float("inf")

def print_half(L):
    for item in L:
        try:
            print(item / 2)
        except Exception:
            continue """

#four
""" def pairwise_mult(L1, L2):
    result = []
    for a, b in zip(L1, L2):
        if isinstance(a, str) or isinstance(b, str):
            raise ValueError
        result.append(a * b)
    return result """

#Assumption
""" def pairwise_mult(L1, L2):
    assert all(isinstance(x, int) for x in L1 + L2)
    return [a * b for a, b in zip(L1, L2)]

print(pairwise_mult([4, 5, 6], [1, 2, 3]))
print(pairwise_mult([4, 5, 6], [1, "2", 3]))

def years_to_days(age_text):
    try:
        age = int(age_text)
    except ValueError:
        print("Invalid number!")
        return None
    assert age >= 0, "Age cannot be negative"
    return age * 365

print(years_to_days("20"))
print(years_to_days("hello"))
print(years_to_days("-5")) """

#spoiler
prices = {"coffee": 50, "tea": 30, "cake": 80}
print(prices["tea"])
prices["juice"] = 45
prices["coffee"] = 60
print(prices)



