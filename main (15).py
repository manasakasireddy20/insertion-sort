def insertionSort(arr):
        # code here
        n=len(arr)
        for i in range(1,n):
            key=arr[i]
            j=i-1
            while j>=0 and arr[j]>key:
                arr[j+1]=arr[j]
                j-=1
            arr[j+1]=key
        return arr
arr=[2,3,5,2,25,20,22]
print(insertionSort(arr))