translations = {
  "hello":"hola",
  "thank you":"gracias",
  "sorry":"lo siento",
  "love":"amor",
  "red":"rojo",
  "death":"muerte"
}

done = False

print('Type "done" at any time to exit')

while done == False:
  word = input("Plaese, enter an English word or phrase here:")
  word = word.lower() # so all the user input is in lower case
  if word == "done": # ends the programm
    done = True 
  elif word in translations: # in this code block it checks weather or not the phrase is in the dict. & finds the translation
    print("Here is your translation:")
    print(translations.get(word))
  else:
    print("Not in the dictionary!")