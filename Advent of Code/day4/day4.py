def acc_grid(lst):
    rows = len(lst)
    cols = len(lst[0])

    sum = 0

    new_lst = []

    neighbour = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    for i in range(rows):
        for j in range(cols):
            if lst[i][j] != '@':
                continue
            
            count = 0

            for nr, nc in neighbour:

                r = i + nr
                c = j + nc

                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if lst[r][c] == '@':
                    count += 1

            if count < 4:
                sum += 1
    
    print(sum)

def access():
    sum = 0
    with open('input.txt') as f:
        lst = f.readlines()
        return acc_grid(lst)


def acc_grid_mod(lst):
    rows = len(lst)
    cols = len(lst[0])

    sum = 0

    to_rem = []

    new_lst = []

    neighbour = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    for i in range(rows):
        for j in range(cols):
            if lst[i][j] != '@':
                continue
            
            count = 0

            for nr, nc in neighbour:

                r = i + nr
                c = j + nc

                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if lst[r][c] == '@':
                    count += 1


            if count < 4:
                sum += 1
                to_rem.append((i, j))

    
    for i in range(rows):
        row_l = list(lst[i])
        for j in range(len(row_l)):
            if (i, j) in to_rem:
                row_l[j] = 'x'
        new_lst.append(''.join(row_l))


    return sum, new_lst

def access2():
    sum = 0
    c_sum = 0
    with open('input.txt') as f:
        lst = f.readlines()
        c_sum = acc_grid_mod(lst)
        while c_sum[0] > 0:
            sum += c_sum[0]
            c_sum = acc_grid_mod(c_sum[1])
        
    print(sum)


def main():  
    access()
    access2()

if __name__ == '__main__':
    main()
           
