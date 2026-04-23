sentence = input("enter a sentence: ")

result = ""

for i in range (len(sentence)):
    if i % 2 == 0:
        result += sentence[i].upper()
    else:
        result += sentence[i].lower()

print(result)            



