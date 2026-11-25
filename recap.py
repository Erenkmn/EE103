""" data = (10, 20, (30, 40), 50, 60) 
print(len(data))
print(data[2][1])
print(data[-3][-1])
a , b = data[:2]
a , b = b , a
print(a,b)

list_data = [5, 10, 15, 20, [9, 7], 25] 
print(len(list_data))
list_data.append(30)
list_data.insert(2,12)
print(list_data)
list_data.remove([9,7])
print(list_data)
list_data[0] = 100
list_data.pop(-1)
print(list_data) 
ascending= list_data.sort()
print(ascending)
descanding = list_data.sort(reverse = True)
 """


""" def analyze_tuples(L):
    listy = []
    for i in L:
        listy.append(i**2)
    return listy

tuppy = (1, 2, 5, 7, 12)
print(analyze_tuples(tuppy))
 """


""" numbers = [3, 6, 9, 12, 15, 18]
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)

odd_square = [x**2 for x in numbers if x % 2 ==1]
print(odd_square)

for i , j in enumerate(numbers):
    print(f"{j}'s index number :{i}") """


L1 = [1, 2, 3] 
L2 = L1 
L3 = L1[:] 
L2[0] = 100 
L3[1] = 200
