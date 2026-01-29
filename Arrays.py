def find_largest(a):
    largest=a[0]
    smallest=a[0]

    for i in a:
        if i>largest:
         largest=i
        if i<smallest:
           smallest=i 
    return largest,smallest
a=[100,2,2,300.1,12]
largest, smallest = find_largest(a)

print("Largest element is:", largest)
print("Smallest element is:", smallest)