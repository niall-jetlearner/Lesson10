my_set = {1,2,3,4,}

my_set2 = set([3,4,5,6])

print (my_set)
print (my_set2)

s = {1,2,2,3}
print(s)

s.add(4)
print(s)

s.remove(2)

s.discard(10)

s.clear()
print(s)

a = {1,2,3}
b = {3,4,5}

print (a | b)

print (a & b)

print (a - b)
print (b - a)

print (a ^ b)