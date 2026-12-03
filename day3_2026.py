import numpy as np

data_path = 'day3_2026.txt'

with open(data_path) as f:
    data = f.read().split('\n')
    
data = np.array(data[:-1])

data_array = np.zeros((len(data), len(data[0])), dtype=int)
    
for i in range(len(data)):
    row = data[i]
    for j in range(len(row)):
        if row[j] == '.':
            data_array[i][j] = 0
        elif row[j] == '#':
            data_array[i][j] = 1

total_squares = 0

# Test
# data_array = np.ones((5, 5), dtype=int)
# data_array = np.array([[1, 0, 1, 0, 1],
#                        [0, 0, 0, 0, 0],
#                        [1, 0, 1, 0, 1],
#                        [0, 0, 0, 0, 0],
#                        [1, 0, 1, 0, 1]])

for i in range(len(data_array)):
    for j in range(len(data_array[i])):
        if data_array[i][j] != 1:
            continue
        for k in range(1, min(len(data_array) - i, len(data_array[i]) - j)):
            if (data_array[i + k][j] == 1 and data_array[i][j + k] == 1 and data_array[i + k][j + k] == 1):
                total_squares += 1
                

print(total_squares)

total_squares = 0

## Part 2
for i in range(len(data_array)):
    for j in range(len(data_array[i])):
        for k in range(1, min(len(data_array) - i, len(data_array[i]) - j)):
            for r in range(k):
                if data_array[i][j + r] == 1 and data_array[i + r][j + k] == 1 and data_array[i + k][j + k - r] == 1 and data_array[i + k - r][j] == 1:
                    total_squares += 1
                

print(total_squares)