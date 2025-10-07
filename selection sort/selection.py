arr = [20,50,30,40,10]
n = len(arr)

for i in range(n-1):
    key = i
    for j in range(i+1, n):
        if arr[j] < arr[key]:
            key = j
    temp = arr[i]
    arr[i] = arr[key]
    arr[key] = temp

print(arr)