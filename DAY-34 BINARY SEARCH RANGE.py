# Binary Search Range
'''searched in a sorted array 
   binary search in range
   search in range of possible answers

Approach:
1. define low=minimum possible answers(range)
2. define high=maximum possible answers(range)
3. take mid
4. check if mid==answer
5. if < ==> try all elements in the left
6. if > ==> try all elements in the right
'''

# write a code to print the evaluation of BINARY SEARCH and print the RANGE of SEARCH.
# Instead of using SQRT Function search the answer Range and find the SQUARE ROOT (FLOOR VALUE) 
# using BINARY SEARCH in RANGE.
# follow notes for question boat


# write a code to print the evaluation of BINARY SEARCH and print the RANGE of SEARCH.
'''arr=list(map(int,input("Enter Elements:").split()))
target=int(input("Enter the Target Value:"))
low=0
high=len(arr)-1
while low<=high:
    print("Searching in the Range of",low,"to",high)
    mid=(low+high)//2
    if arr[mid]==target:
        print("Element found at Index:",mid)
        break 
    elif arr[mid]<target:
        low=mid+1
    else:
        high=mid-1
        
if low>high:
    print("Element Not Found")''' 
    
    
# Instead of using SQRT Function search the answer Range and find the SQUARE ROOT (FLOOR VALUE) 
# using BINARY SEARCH in RANGE.
'''n=int(input("Enter a Number:"))
low=0
high=n
ans=0
while low<=high:
    mid=(low+high)//2
    if mid*mid<=n:
        ans=mid
        low=mid+1
    else:
        high=mid-1
print("Square Root (FLOOR RANGE):",ans)'''


# Follow notes for question boat 
'''w1=list(map(int,input("Enter Weights:").split()))
d1=int(input("Enter Days:"))
low=max(w1)
high=sum(w1)
while low<=high:
    mid=(low+high)//2
    day=1
    current=0
    for w in w1:
        if current+w>mid:
            day+=1
            current=0
        current+=w
    if day<=d1:
        ans=mid 
        high=mid-1 
    else:
        low=mid+1
print("Minimum Capacity to Ship within",d1,"Days:",ans)'''


# MONKEY EATING BANANAS, USING BINARY SEARCH RANGE *****

# AGGRESSIVE COWS, USING BINARY SEARCH RANGE *****

# COCO EATING BANANAS, USING BINARY SEARCH RANGE *****