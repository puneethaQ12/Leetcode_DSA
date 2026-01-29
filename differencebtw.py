

#find the diff bw largest and smallest

def diff_btw(a):

    smallest=largest=a[0]

    for i in a:
        if i <smallest:
            smallest=i
        if i>largest:
            largest=i

    return largest- smallest
a=[10, 3, 5, 20, 7]
print("Maximum difference",diff_btw(a))