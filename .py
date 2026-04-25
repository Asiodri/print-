import random
def function_int (num , m):

    list_1 = [num]
    for i in range(m+1):
        r = num + num / random.randint(1,10)

        list_1.append(r)
    return list_1
a = int(input())
b = int(input())
print(function_int(a, b))
