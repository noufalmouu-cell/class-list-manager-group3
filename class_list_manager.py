# Class List Manager - Group 3
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]


# ===== Each student adds her function BELOW this line =====

# Written by: Nouf bin muammar (task 1)
def count_names(names):
    return len(names)
# Written by: Hoor Alrowais (task 8)
def remove_duplicates(names):
    unique_names = []
    for name in names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names
      #Written by : yara al saqan (task 2)
def search_name(names,name):
    return name in names
def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))
    print("Number of names:", count_names(names))
    print("Unique names:", remove_duplicates(names))
    print("Is Lama in the list?", search_name(names,"Lama"))


main()
