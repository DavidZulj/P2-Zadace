def parni(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

def neparni(n):
    for i in range(n):
        if i % 2 != 0:
            yield i

n = int(input("Unesi broj: "))

print("Parni:")
for x in parni(n):
    print(x, end=" ")

print("\nNeparni:")
for x in neparni(n):
    print(x, end=" ")
