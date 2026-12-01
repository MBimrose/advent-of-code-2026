import numpy as np

data_path = 'day1_2026.txt'

with open(data_path) as f:
    data = f.read().split('\n')
    
data = data[:-1]

data = np.array(data).astype(int)

values, counts = np.unique(data, return_counts=True)

freq_sort = np.argsort(-counts)

order_nums = values[freq_sort]

result = order_nums[:3].prod()

print(result)

## Part 2
freq_sort = np.argsort(counts)

order_nums = values[freq_sort]

result = order_nums[:3].prod()

print(result)