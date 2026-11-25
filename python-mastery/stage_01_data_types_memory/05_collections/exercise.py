import sys
b = [1, 2, 3]
c = ["x" * 1000, "y" * 1000, "z" * 1000]
d = []
e = [5,6,7,8,9,10,11]

print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))
print(sys.getsizeof(e))

# the size of both are equal as the size of the object header would be 56 for both and then 8 * 4(considering here 4 could be the allocation)
# the above answers the 2nd question as well, allocated could be 4

a = []

print(sys.getsizeof(a)) # 56 only the object header 46 for metadata and the 16 for GC

a.append(1)

print(sys.getsizeof(a)) # 56 + 4*8 = 88 --> thats what a fresh allocation will get, by default 4, just checked in previous exercise

a.append(2)

print(sys.getsizeof(a)) # stays same as the size is with in range of allocation

a.append(3)

print(sys.getsizeof(a)) # still the same

a.append(4)

print(sys.getsizeof(a)) # still stays same

a.append(5)

print(sys.getsizeof(a))# now it will change to 120 (already did this exercise before, every exceeded allocation adding 32 bytes, which gives space for 3 more append before changing allocation)

a.append(6)

print(sys.getsizeof(a))

a.append(7)

print(sys.getsizeof(a))

a.append(8)

print(sys.getsizeof(a))

a.append(9)

print(sys.getsizeof(a)) # now to 152

p = [1]

print(p)

print(sys.getsizeof(p)) # 88 56 + 4*8

for i in range(2,5):
    p.append(i)

print(f"p: {p}")

print(sys.getsizeof(p)) # 88 56 + 4*8

for i in range(5,25):
    p.append(i)

print(f"p: {p}")

print(sys.getsizeof(p)) # allocation should change 24 + 3(24//8) + 6 = 32 (32*8 = 256) = 56 + 256 = 312

q = [1,2,3]

print(q)

print(f"raw q size: {sys.getsizeof(q)}") # would be 88 (56 + 32)

for i in range(4,20):

    print(f"appending {i}")

    alloc = (sys.getsizeof(q) - 56) // 8

    print(f"Allocation now: {alloc}")

    print(f"Next element will change the allocation? {(len(q) + 1) > alloc}")

    if len(q)+1 > alloc:
            print(f"the length of q would be: {len(q)+1} and exceeds the allocation, Allocation will now change")

    q.append(i)
    
    print(q)
    print(len(q))
    print(sys.getsizeof(q))

    print(f"Allocation after appending: {(sys.getsizeof(q) - 56) // 8}, will change at {((sys.getsizeof(q) - 56) // 8) + 1}")