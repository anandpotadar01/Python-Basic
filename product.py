def product(arr):
    ans=[]
    for i in range(len(arr)):
        res=1
        for j in range(len(arr)):
            if i!=j:
                res=res*arr[j]
        ans.append(res)
    return ans
print(product([1,2,3,4]))