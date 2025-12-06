# Function to delete duplicates and print required outputs
def delete_duplicates(lst):
    print("*** Delete duplicate ***")
    print(f"Enter list : {' '.join(lst)}")

    # Display the list before delete (without quotes around each element)
    print(f"Before delete : {lst}")

    # Track counts of each element
    data_counts = {}
    for item in lst:
        data_counts[item] = data_counts.get(item, 0) + 1

    # Prepare lists for unique items and for deleted data
    unique_items = []
    deleted_data = []

    # Identify duplicates and populate unique list
    for item, count in data_counts.items():
        if count > 1:
            deleted_data.append((item, count - 1))
        unique_items.append(item)

    # Display deleted data
    print("Deleted Data :")
    for data, count in deleted_data:
        print(f"data : {data}, data_count : {count}")

    # Display list after delete (without quotes around each element)
    print(f"After delete : {unique_items}")
    print("===== End of program =====")

# Main code to take input from the user
input_str = input("Enter elements separated by spaces: ")
input_list = input_str.split()  # Splitting input directly keeps elements as strings
delete_duplicates(input_list)