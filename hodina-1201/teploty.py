teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]
teploty.append(-10)
print(teploty)
print(teploty[0])
print(teploty[3])




soucet = 0
i=0
while i < len(teploty):
    soucet += teploty[i]
    i+=1
print(soucet/ len(teploty))

print(f"teplota poslední den: {teploty[len(teploty)-1]}") 

i = len(teploty) 
while i > 0:
    print(teploty[i-1])
    i -= 1

i = len(teploty) 
while i >= -len(teploty):
    print(teploty[i-1])
    i -= 1
