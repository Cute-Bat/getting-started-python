todo_list = []
done = False

print("Type 'done' at any time to exit")

while done == False:
    new_item = input("Add an item to the to do list.")
    if new_item == "done":
        done = True
        print(todo_list)
    else:
        todo_list.append(new_item)
