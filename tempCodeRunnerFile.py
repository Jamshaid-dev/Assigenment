

num = [21, 42, 23, 19,43]
min = num[0]
max = [0]
for i in num:
    if i < min:
        min = i
    if i > min:
        max = i
        
print(min,max)