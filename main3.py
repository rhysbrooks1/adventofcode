total = 0

with open('input-day-3', 'r') as file:
    
    for line in file:
        bank_str = line.strip()
        max_joltage = 0
        
        
        for i in range(len(bank_str)):
            tens = int(bank_str[i])
            
            for j in range(i + 1, len(bank_str)):
                ones = int(bank_str[j])
                
                current_joltage = (tens * 10) + ones
                
                if current_joltage > max_joltage:
                    max_joltage = current_joltage
        
        total += max_joltage

print(total)
