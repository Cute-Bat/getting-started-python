# Give the class a name
class PersonalAssistant:
  # Add an __init__ function here
  def __init__(self, contacts, todos):
    self.contacts = contacts 
    self.contacts = {'Ann': 'Marketing Coordinator', 'Chelsea': 'Software Developer', 'Nichole': 'Sales Representative', 'Max': 'Technical Writer'}
    self.todos = todos 
    self.todos = []
  # Complete the get_contact function code
  def get_contact(self, name):
    if name in self.contacts:
      return name + " : " + self.contacts.get(name)
    else:
      return "Not in the contacts!"
  def add_todo (self, new_item):
    self.todos.append(new_item) # will add a new item to the todo-list when the user inputs it!
  def remove_todo (self, todo_item):
    if todo_item in self.todos:
    # Get the todo_item index in list
      index = self.todos.index(todo_item)
      # pop the index for todo_item in todos list
      self.todos.pop(index)
    else:
      print("Todo is not in list!")
  def get_todos (self):
    return self.todos
  def get_birthday(self, name):
    if (name == "Brüderchen"):
      print ("27.01.1992")
    elif (name == "Jessy"):
      print("25.01.2013")
    elif (name == "Oma Marie"):
      print("02.02.1914")
    else:
      print("Can't find this person in the database ;-)")


# Code to test output of the class
assistant = PersonalAssistant(contacts={}, todos=[]) # this function always needs it's positional arguments (contacts={}, todos=[]), which are defined in the __init__!

print(assistant.get_contact("Max"))

assistant.add_todo("Pick up groceries!")
print(assistant.get_todos())

assistant.get_birthday("Jessy") # braucht kein print, weil in der Funktion (siehe Zeile 30)schon ein print() ist!
