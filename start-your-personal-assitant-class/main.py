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

# Code to test output of the class
assistant = PersonalAssistant(contacts={}, todos=[]) # this function always needs it's positional arguments (contacts={}, todos=[]), which are defined in the __init__!
# Change name to one from your contacts
print(assistant.get_contact("Max"))