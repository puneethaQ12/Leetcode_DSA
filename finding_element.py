def fiinding_element(a,target):
    for i in a:
        if i==target:
            return i
    return False
        
a=[1000,0,22]
target=9
print("I found the element",fiinding_element(a,target))


