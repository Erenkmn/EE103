""" full_name = input("Enter your full name: ")
student_id = input("Enter your student ID: ")
instructor = (full_name, student_id)
read_full_name = instructor[0]
list_full_name = read_full_name.split()
full_name_sorted = sorted(list_full_name)
list_full_name.reverse()
print(" ".join(list_full_name))
 """

""" import copy

L1 = ["Anna", "Bell", ("age", 40), ["gender", "female"]]
L2 = L1
L2[0] = "Cathy"
print(L1)
L3 = L1.copy()
L3[1] = "Diana"
print(L1)
print(L3)
L4 = copy.deepcopy(L1)

 """

""" def remove_odds(L) :
    Lcik = L[:]
    for i in L :
        if i % 2 != 0 :
            Lcik.remove(i)
    return Lcik

L = [i for i in range(1,100)]
print(remove_odds(L)) """

""" def scale_list(L,k):
    Lcik = L[:]
    for i in range(len(Lcik)):
        Lcik[i] *= k
    return Lcik """