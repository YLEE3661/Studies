def fibonacci(n):
    a_list=[1,2]
    i=2
    total=2
    while a_list[i-1]+a_list[i-2]<n:
        a_list.append(a_list[i-1]+a_list[i-2])
        if a_list[i]%2==0:
            total+=a_list[i]
        i+=1
    return total
