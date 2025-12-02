def invalid_type(n):
    #repeating sequence only twice
    # part one
    len_seq = len(str(n))
    str_n = str(n)

    if len_seq % 2 == 0:
        if str_n[ : len_seq//2] == str_n[len_seq//2 : ]:
            return True
    # start with zero
    #if n[0] == '0':
    #   return True

def invalid_id():
    sum_inv = 0
    with open('/Users/ihsanmuhammad/Documents/Programming Projects/Advent of Code/day2/input.txt') as f:
        data = f.read()
        lst = data.split(',')
        for i in lst:
            spl = i.split('-')
            start = int(spl[0])
            end = int(spl[1])
            for j in range(start, end + 1):
                if invalid_type(j):
                    sum_inv += j
                continue
    print(sum_inv)


def repeat_char(n):
    str_n = str(n)
    new_n = str_n + str_n
    return str_n in new_n[1: -1]   

def invalid_id2():
    sum_inv = 0
    with open('/Users/ihsanmuhammad/Documents/Programming Projects/Advent of Code/day2/input.txt') as f:
        data = f.read()
        lst = data.split(',')
        for i in lst:
            spl = i.split('-')
            start = int(spl[0])
            end = int(spl[1])
            for j in range(start, end + 1):
                if repeat_char(j):
                    sum_inv += j
                continue
    print(sum_inv)
    
invalid_id()
invalid_id2()