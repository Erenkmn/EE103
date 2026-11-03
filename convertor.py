def binary_convertor(number):
    binary = ""
    while number > 0:
        binary = str(number % 2) + binary
        number = number // 2
    binary = binary[::-1] 
    print(f"The binary representation is: {binary}")
    return binary

