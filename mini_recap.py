#BASIC SYNTAXİNG
""" year = int(input("What year is this ?"))
sum_num = 0
for i in range(len(str(year))):
    sum_num += year%10
    year //=10
print(sum_num)
    """ 


#DEMONSTRATE FLOATİNG ERROR

x = 0.1
y = 0.2
result = x + y
print(result == 0.3)
if 0.3-1e-4 < result < 0.3+1e-4 :
    print(True)
else:
    print(False)