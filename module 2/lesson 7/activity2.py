start = int(input("Enter the start number:"))
end = int(input("Enter the end number:"))
for number in range(start,end+1):
    if number < 0:
        continue
    print(number)