""" L=[]
for i in [2, 'a', 4, [1,2] ]:
    L.append(i)
print(len(L))
print(L[0])
print(L[1:3])
print(L[3])

L_2 = [2, 'a'] + [5, 6]
print(L_2)

print(max([3, 5, 0]))

L[3] = 'I am mutable'
print(L) """
""" 
L = ['a', 'b', 'c']
print(''.join(L))
print('_'.join(L))

L = [1, 2, 3]
#print(''.join(L))
#because join function is for strings not for integers
greet_anna = 'Hello Anna'
words = greet_anna.split()
print(words)
print(' '.join(words)) """

""" 
def reverse_words(sen): 
    senv = sen.split()
    senv.sort(reverse = True)
    senx = " ".join(senv)
    return senx

print(reverse_words("Hello it's you !")) """

""" L = [4,2,7]
L.sort()
print(L)
L.reverse()
print(L) """

""" def organize_words(sen): 
    senl = sen.split(" ")
    senl1 = senl[:]
    senl2 = senl[:]
    senl3 = senl[:]
    senl1.sort()
    senl2.sort(reverse = True)
    senl3.reverse()
    tuppy = (senl1, senl2, senl3)
    return tuppy

print(organize_words("look at this photograph")) 
 """

""" def multiply_n(L,n):
    return [x*n for x in L]

print(multiply_n([1,2,3,4],3))
 """

""" L = [1,2,3,4] 
for i in range(len(L)): 
    L.append(i) 
    if len(L) > 6:
        break
print(L)
 """

""" L = [1,2,3,4] 
i = 0 
for e in L:
    L.append(i) 
    i +=1  """

""" L1 = [2,1,3] 
L2 = [4,5,6] 
L3 = L1 + L2 
L1.extend([0,6])
L1.append([0,6]) 
L2.extend([[1,2],[3,4]]) # Observe the differences of extend and append. 
print(L1)
print(L2)
print(L3) """


""" L = [1,2,3,4] 
for e in L: 
    L = L + L """

""" L1 = [4,5,6] 
id(L1) 
L1.append(8) 
print(id(L1)) # Same id? 
print(L1)
L1.clear() 
print(id(L1)) # Same id? 
print(L1) """


""" L2 = [4,5,6] 
print(id(L2)) 
L2.append(8) 
L2 = [] 
print(id(L2)) # Same id?  """

""" def add_or_subtract(odd_even: list, numbers: list): 
    for i in odd_even:
        if i % 2 == 0:
            numbers.append(i)
        elif i % 2 == 1:
            numbers.remove(i)
    return numbers
 """


""" 
L1 = [4,5,6,2,3,1] 
del(L1[2]) 
print(L1)
L1 = [4,5,6,2,3,1] 
L1.pop() 
print(L1)
L1 = [4,5,6,2,3,1] 
L1.remove(6) 
print(L1)
 """

""" def remove_all(L: list, e: int):
    for i in L:
        if i == e:
            L.remove(i)
    return L """


""" def remove_all(L, e):
    L_copy = L[:] 
    for elem in L_copy : 
        if elem== e: 
            L.remove(e) """


""" List_1 = [[1,2],[3,4],[5,'foo']] 
List_2 = List_1
List_2[2][1] = 6 
print(List_2)
 """


""" 
import copy 
List_1 = [[1,2],[3,4],[5,6]] 
List_2 = List_1[:] 
List_3 = copy.copy(List_1) 
List_4 = copy.deepcopy(List_1) 
List_1.append([7,8])  
print(List_1)
List_1[1][0] = 33
print(List_1)
print(List_2)
print(List_3)
print(List_4) """
