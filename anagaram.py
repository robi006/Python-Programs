word1 = input("Enter the first word: ")
word2 = input("Enter the second word: ")
check = 0
for i in word1:
  if i not in word2:
    check += 1
if check > 0:
  print(f"The given words {word1} and {word2} are not an Anagram!")
else:
  print(f"The given words {word1} and {word2} are Anagram!")