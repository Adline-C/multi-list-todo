numbers=list(map(int,input("Enter numbers separated by space: ").split()))
if len(numbers)==0:
    print("The list is empty.")
else:
    for i in range(len(numbers)):
        if i == 0:
            largest = numbers[i]
        elif numbers[i] > largest:
            largest = numbers[i]
    print("The largest number in the list is:", largest)