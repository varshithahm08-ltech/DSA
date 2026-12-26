numbers=[10,40,20,40,30]
unique=list(set(numbers))
unique.sort()
if len(unique)>=2:
    print("second largest:",unique[-2])
else:
    print("no second largest number")