
def password():
    '''
    password finds the number of times the combination results in zero
    '''
    comb = []
    for i in range(100):
        comb.append(i)

    pointer = 50

    count_0 = 0

    with open('/Users/ihsanmuhammad/Documents/Programming Projects/Advent of Code/day1/input.txt', 'r') as f:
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


def password_method():
    '''
    password finds the number of times the combination results or in zero or passes through zero
    '''
    comb = []
    for i in range(100):
        comb.append(i)

    pointer = 50

    count_0 = 0

    with open('/Users/ihsanmuhammad/Documents/Programming Projects/Advent of Code/day1/input.txt', 'r') as f:
        for ins in f:

            dir = ins[0]
            steps = int(ins[1:])
            start = pointer

            if dir == 'L':

                for j in range (steps):
                    pointer -= 1
                    if pointer == 0:
                        count_0 += 1
                    if pointer < 0:
                        pointer = 99

            if dir == 'R':
                for j in range (steps):
                    pointer += 1
                    if pointer > 99:
                        pointer = 0
                    if pointer == 0:
                        count_0 += 1


            
    print(count_0)

def main():
    password()
    password_method()

if __name__ == '__main__':
    main()