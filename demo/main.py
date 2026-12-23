from turtle import left, right


a= [3,1,10,6,0]
def merge_sort(a):
    n = len(a)
    mid = len(a) //2
    
    
    if n<= 1:
        return a
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    
i = 0
j = 0

result =[]
while i < len(left) and j < len(right):
    if left[i] < right[j]:
        result.append(left[i])
        i += 1
    else:
        result.append(right[j])
        j += 1
