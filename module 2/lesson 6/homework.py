start = int(input("Enter the start number:"))
end = int(input("Enter the end number:"))
even_count = 0
odd_count = 0
sum_multiples_3_5 = 0
sum_of_digits = 0

even_and_multiple_of_5_count = 0

for number in range(start, end + 1):
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
    if number % 3 == 0 or number % 5 == 0:
        sum_multiples_3_5 += number
    temp_number = abs(number)
    while temp_number > 0:
        digit = temp_number % 10
        sum_of_digits += sum_of_digits
        temp_number = temp_number // 10
    if number % 2 == 0 and number % 5 == 0:
        even_and_multiple_of_5_count += 1
print("\n--- Data Detective Satistics ---")
print(f"Even numbers count: {even_count}")
print(f"Odd numbers count: {odd_count}")
print(f"Sum of numbers that are multiples of 3 or 5: {sum_multiples_3_5}")
print(f"Total sum of all digits: {sum_of_digits}")
print(f"Bonus: Even and multiple of 5 count: {even_and_multiple_of_5_count}")