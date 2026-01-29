def running_sum(a):
    result=[]
    currrent_pos=0

    for num in a:
        currrent_pos+=num
        result.append(currrent_pos)

    return result

a=[10,20,30,40,50]
print("Prefix sum",running_sum(a))
