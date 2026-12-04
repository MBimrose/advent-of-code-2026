import numpy as np

data_path = 'day4_2026.txt'

with open(data_path) as f:
    data = f.read().split('\n')
    
data = np.array(data[:-1])

# max_length = 0

# for row in data:
#     if len(row) > max_length:
#         max_length = len(row)
    
# from itertools import product

# code_list = ['r', 'o', 'y', 'g', 'b', 'v']

# candidate_list = []

# len_candidates = 0

# for length in range(1, 9):
#     for combo in product(code_list, repeat=length):
#         candidate_code = ''.join(combo)
#         candidate_list.append(candidate_code)
        
# print(candidate_list[:10])

# for idx, row in enumerate(data):
#     print(f"Row {idx}/{len(data)}: {row}")
#     question_index = [x for x, char in enumerate(row) if char == '?']
#     for candidate in candidate_list:
#         check = candidate*max_length
#         check = check[:len(row)]
#         check = "".join(char for i, char in enumerate(check) if i not in question_index)
#         row_check = "".join(char for i, char in enumerate(row) if i not in question_index)
#         if check == row_check:
#             len_candidates += len(candidate)
#             break

# print(len_candidates)

## Part 2
data_path = 'day4_2026.txt'

with open(data_path) as f:
    data = f.read().replace('\n', '')
    
candidate_barcode = ''

code_list = ['r', 'o', 'y', 'g', 'b', 'v']

max_length = len(data)

# question_index = [x for x, char in enumerate(data) if char == '?']
# data_check = "".join(char for i, char in enumerate(data) if i not in question_index)

# print(data)
# print(data_check)


print(data)

def all_indices_match(strings: list[str]) -> bool:
  # zip(*strings) yields tuples of characters at index 0, index 1, etc.
  for col in zip(*strings):
    non_wildcards = set(col) - {"?"}
    if len(non_wildcards) > 1:
      return False
  return True


for idx, char in enumerate(data):
    chunks = [data[i : i + idx+1] for i in range(0, len(data), idx+1)]
    chunks[-1] = chunks[-1].ljust(idx+1, '?')
    if all_indices_match(chunks):
        candidate_barcode = chunks[0]
        break

print(candidate_barcode)
print(len(candidate_barcode))
    
    
    
# for idx, char in enumerate(data):
    
#     candidate_barcode += char
#     if char == '?':
#         for code in code_list:
#             candidate_barcode = candidate_barcode[:idx] + code + candidate_barcode[idx+1:]
#             check = candidate_barcode*max_length
#             check = check[:max_length]
#             check = "".join(char for i, char in enumerate(check) if i not in question_index)
#             if check == data_check:
#                 break
#     check = candidate_barcode*max_length
#     check = check[:max_length]
#     check = "".join(char for i, char in enumerate(check) if i not in question_index)
#     if check == data_check:
#         break
#     print(idx, candidate_barcode)

# print(data)
# print(candidate_barcode)
# print(len(candidate_barcode))    