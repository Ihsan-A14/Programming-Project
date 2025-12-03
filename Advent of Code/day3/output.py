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


                
                    

output()