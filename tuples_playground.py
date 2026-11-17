#   indices and slicing 
seq = (2,"a",4,(1,2))
print(seq)
print(len(seq))
print(seq[0])
print(seq[3])
print(seq[-1])
print(seq[-2:])
print(seq[1:3])

#   Swap variables 
""" seq[0] = seq[1]
seq[1] = seq[0]
print(seq) 
I could not change the values of the tuple .
"""

""" temp = seq[0]
seq[0] = seq[1]
seq[1] = temp
print(temp) 
It is also not change because tuple is immuteable.
"""

""" seq[0,1] = seq[1,0]
print(seq)
Another mistake.
 """


#   Returning more than one value 
def name_splitter(full_name):

    first_name, last_name = full_name.split(" ")
    return (first_name, last_name)

nickky = name_splitter("Johnny Joestar")
print(nickky)
print(type(nickky))

def char_counts(s):

    s = s.lower()
    vovels = "aeiou"
    count_vov = 0
    count_con = 0
    for i in s:
        if i in vovels:
            count_vov +=1
        elif i in " ,.":
            continue
        else:
            count_con +=1
    return (count_vov, count_con)
print(char_counts("Merhaba hocam, eger ki okuyorsaniz."))

def mean(*args): 
    tot = 0 
    reallen_args = 0
    for i in args:
        if type(i) == int:
            tot += i
            reallen_args += 1
    return tot/reallen_args
    
print(mean(1,2,3,4,5,6,7,8,"a"))











