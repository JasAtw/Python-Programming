from random import *
characters = ["Natsu", "Lucy", "Erza", "Gray", "Sting", "Rogue"]
print(characters)

shuffle(characters)
print(characters)

sentence = ""
for character in characters:
    if character == characters[-1]:
        sentence = f"{sentence}{character}."
    elif character == characters[-2]:
        sentence = f"{sentence}{character} and "
    else:
        sentence = f"{sentence}{character}, "
print(sentence)



    
