def range_of_numbers(start_num, end_num):
    if start_num >= end_num:
        return [start_num]
    r = range_of_numbers(start_num, end_num-1)
    r.append(end_num)
    return r


print(range_of_numbers(3, 9))