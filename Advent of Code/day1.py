
def password():
    '''
    password finds the number of times the combination results in zero
    '''
    comb = []
    for i in range(100):
        comb.append(i)

    pointer = 50

    count_0 = 0

    with open('input.txt', 'r') as f:
        for ins in f:
            if ins[0] == 'L':
                pointer -= int(ins[1:])
                while pointer < 0:
                    pointer += 100
                count_0 += 1 if comb[pointer] == 0 else 0
            if ins[0] == 'R':
                pointer += int(ins[1:])
                while pointer >= 100:
                    pointer -= 100
                count_0 += 1 if comb[pointer] == 0 else 0
                
    print(count_0)


def main():
    password()

if __name__ == '__main__':
    main()