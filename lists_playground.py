#Lists: Indices and slicing
list_seq = [2,"a",4,[1,2]]
print(len(list_seq))
list_seq[3]
list_seq[-1]
list_seq[3][0]
list_seq[1]
list_seq[-2:] 
list_seq[1:3]

# Part 1: Define and append

L1 = ['re']
L2 = ['mi']
L3 = ['do']
L4 = L1 + L2 
print(L4)
L3.append(L4)
L = L1.append(L3) 
print(L3)
print(L)
print(L1)

# Part 2: Step-by-step modifications

notes = ['do', 're', 'mi'] 
notes.extend(['fa', 'sol', 'la', 'si']) # ['do', 're', 'mi', 'fa', 'sol', 'la', 'si'] 
notes.insert(6, 'ti')  # ['do', 're', 'mi', 'fa', 'sol', 'la', 'ti', 'si'] 
notes[0] = 'DO' 
notes[1:3] = ['RE', 'MI'] # ['DO', 'RE', 'MI', 'fa', 'sol', 'la', 'ti', 'si'] 
notes.remove('ti') # ['DO', 'RE', 'MI', 'fa', 'sol', 'la', 'si'] 
last_note = notes.pop()   # last_note = 'si' 
notes.pop(2)            
del notes[0]              
notes.reverse()         
notes.sort()            
notes.clear()            
  # removes 'MI' 
# removes 'DO'; # ['RE', 'fa', 'sol', 'la'] 
  # ['la', 'sol', 'fa', 'RE'] 
  # ['RE', 'fa', 'la', 'sol'] (uppercase comes before lowercase in ASCII) 
 # [] clears the list 


#Compute the sum of elements in a list

total=0
dummy_range = range(10)
dummy_list1 = []
dummy_list2 = []
for i in dummy_range:
    dummy_list1.extend([i])
dummy_list2.append(dummy_list1)
print(dummy_list1 == dummy_list2)


#Lists: Enumerate 

dummy_list=[x**2 for x in range(10)]
print(dummy_list)
for index, value in enumerate(dummy_list):
    print(f"Indeks: {index} -> Value: {value}")


#Lists: Return a tuple - Length and  square 

def length_and_square(L):
    lenght=0
    listy = []
    for i , v in enumerate(L):
        lenght +=1
        listy.extend([v**2])
    return (lenght , listy)
print(length_and_square([1,3,5]) )


#Mutability: Lists vs. Tuples 
my_list = [1,3,5] 
my_tuple = (1,3,5)
my_list[1] =5
#my_tuple[1] = 5
print(my_list)
print(my_tuple)

#Because tupples are immuteable but lists are muteable
