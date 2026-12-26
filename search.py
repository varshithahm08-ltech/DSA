numbers=[10,20,30,40,50]
target=30
found=false
for num in numbers:
    if num ==target:
        found=true
        break
    if found:
        print("element found")
    else:
        print("element not found")