def pivotal_index(a):
    total_sum=0
    for num in a:   
        total_sum +=num

    left_sum=0
    for nums in range(len(a)):
        if left_sum==total_sum-left_sum-a[nums]:
            return nums
        left_sum+=a[nums]

    return -1
    
a= [1, 7, 3, 6, 5, 6]
print("Prefix index",pivotal_index(a))
