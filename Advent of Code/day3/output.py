def output():
    sum = 0
    with open('input.txt') as f:
        for i in f:
            tens = 1
            ones = 1
            new_no = 0
            high_no = 0

            for j in range(len(i) - 1):
                if int(i[j]) > tens:
                    tens =  int(i[j])
                    ones = [int(n) for n in i[j+1:] if n.isdigit()]
                    if not ones:
                        continue
                    new_no = (tens * 10 + max(ones))

                if new_no > high_no:
                    high_no = new_no
            sum += high_no

        print(sum)


def output2():
    sum = 0
    with open('input.txt') as f:
        for i in f:
            sum += int(best_12(i))
    print(sum)

def best_12(line):
    line = line.strip()
    digits = 12
    result = []
    sum = 0
    start = 0
    for i in range(digits, 0, -1):
        end = len(line) - i + 1
        max_digit = max(line[start:end])

        
        start = line.index(max_digit, start, end) + 1

        result.append(max_digit)
    
    return ''.join(result)


    

                
                
                    
def main():
    output()
    output2()

if __name__ == '__main__':
    main()