#Project 3: Word Analysis Tool 

#Ask the user for a sentence
sentence=input("Enter the sentence:")

# Word count in the sentence
words=sentence.split()
print("words count:",len(words))

# Character count (excluding spaces)
character_excluding_spaces=sentence.replace(" "," ")

print("character count:",len(character_excluding_spaces))

# Longest word
print("longest word:", max(words, key=len))

# Unique words 
unique_words=set(words)
print("unique words:", unique_words)
