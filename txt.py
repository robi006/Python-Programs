s = input("Enter a sentence: ")

words = s.split()

largest = words[0]
 
for i in words: 
    if len(i) > len(largest):
        largest = i

print("Largest word:", largest)
print("Length:", len(largest)) 