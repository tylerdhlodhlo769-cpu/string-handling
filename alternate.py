sentence = input("Enter a sentence: ")

words = sentence.split()
result = []
for i in range(len(words)):
    if i % 2 == 0:
        result.append(words[i].lower())
    else:
        result.append(words[i].upper())
final_sentence = " ".join(result)

print("Modified sentence:", final_sentence)