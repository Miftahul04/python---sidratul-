# Library Shelf Organizer
print("LIBRARY SHELF ORGANIZER")
print("------------------------------")
shelves = int(input("Enter number of shelves"))
sections = int(input("Enter sections per shelf"))
print()
print("Shelf Layout:")
for shelf in range(1, shelves + 1):
    for section in range(1, sections + 1):
        print(f"Shelf {shelf} - Section {section}", end="  ")
    print()

# Library Shelf Organizer (Continuous Numbering Challenge)
print("LIBRARY SHELF ORGANIZER")
print("------------------------------")
shelves = int(input("Enter number of shelves:"))
sections = int(input("Enter sections per shelf:"))
print()
print("Shelf layout:")
section_number = 1
for shelf in range(1, shelves + 1):
    for _ in range(1, sections + 1):
        print(f"Shelf {shelf} - Section {section_number}", end="  ")
        section_number += 1
    print()