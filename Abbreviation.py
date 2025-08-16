names=input("-Enter the first and the last name in your friends separated by comma : ").split(",")
# Variable
abbreviation_names=[]

# Work the loop 1
for x in names:
    name=x.split()
    print(name)
    
    first=name[0]
    second=name[1]
    
    first_word=first[0]
    second_word=second[0]
    
    Abbreviation=first_word+"."+second_word+"."
    
    # Storage in variable: < abbreviation_names >
    abbreviation_names.append(Abbreviation)

print("Abbreviation Names:")

# Work the loop 2
for y in abbreviation_names:
  print(y)