sum = 50    
count = 0
cur = 0

with open('input-day-1', 'r') as file:

    for line in file:

        if(line[0] == 'L'):

            cur = -1 * (int)(line[1:])

        else:

            cur = (int)(line[1:])
        

        sum = (sum + cur) % 100

        if(sum == 0):

            count += 1



print(count)