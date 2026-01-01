#Find the second larget element
''' arr = [10,10,10]
n = len(arr)
if n<2:
    print(-1)
        
mx = secondmax = float('-inf')
for x in arr:
    if x > mx:
        secondmax = mx
        mx = x
    elif x >secondmax and x < mx :
            secondmax = x
    
    elif x == mx and secondmax == float('-inf'):
        secondmax = -1
        
print(mx)
print(secondmax)'''
def secondlargest(self,arr):
    n = len(arr)
    if n<2:
        return -1
    mx = secondmax = float('-inf')
    for x in arr:
        if x < mx:
            secondmax = mx
            mx = x
        elif x > secondmax and x < mx:
            secondmax = x
        elif x == mx and secondmax == ('-inf'):
            secondmax = -1
    
    return secondmax
