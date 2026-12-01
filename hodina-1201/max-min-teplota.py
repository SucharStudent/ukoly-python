teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]

def max(seznam) :
    maximalni = seznam[0]
    i = 1; 
    while i < len(seznam) :
        if seznam[i] > maximalni :
            maximalni = seznam[i]
        i += 1
    return maximalni

def min(seznam) :
    minimalni = seznam[0]
    i = 1; 
    while i < len(seznam) :
        if seznam[i] < minimalni :
            minimalni = seznam[i]
        i += 1
    return minimalni

print("Maximální teplota je: ", max(teploty))
print("Minimální teplota je: ", min(teploty))