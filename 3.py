def resorted(num):
    num_list = set(num)
    num_sorted = sorted(num_list,reverse=True)
    return num_sorted
result = resorted([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
print(result)
