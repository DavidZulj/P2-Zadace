matrica = [
    [1, 2, 3, 4, 5, 6, 7],
    [2, 3, 4, 5, 6, 7, 8],
    [3, 4, 5, 6, 7, 8, 9],
    [4, 5, 6, 7, 8, 9, 1],
    [5, 6, 7, 8, 9, 1, 2],
    [6, 7, 8, 9, 1, 2, 3],
    [7, 8, 9, 1, 2, 3, 4]
]

zbroj = 0
for i in range(7):
    for j in range(7):
        if i == 0 or i == 6 or j == 0 or j == 6:
            zbroj += matrica[i][j]

for red in matrica:
    print(red)
print(zbroj)
