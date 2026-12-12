people = ["Ann", "Chelsea", "Nichole", "Max"]
title = ["Marketing Coordinator", "Software Developer", "Sales Representative", "Technical Writer"]

company_org = {}

#print(range(len(people)))

for i in range(len(people)):
    person = people[i]
    person_title = title[i]
    # add the new key-value pair to the dictionary:
    company_org[person] = person_title
    # print(company_org): if I leave 'print' here,
                        # it prints every new iteration with the new entry added!

print(company_org)