def acc_grid(lst):
    rows = len(lst)
    cols = len(lst[0])

    sum = 0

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

def main():  
    access()

if __name__ == '__main__':
    main()
           
