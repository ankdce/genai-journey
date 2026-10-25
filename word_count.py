import string

paragraph = """
Python is an amazing programming language. Python is widely used in data science, 
web development, and automation. Learning python opens up many opportunities 
for developers and data analysts alike.
"""
print(paragraph)
# Clean punctuation so punctuation doesn't attach to words
for char in string.punctuation:
    paragraph = paragraph.replace(char, "")

print("print after removing punctuation")
print(paragraph)
# 2. Make text lowercase AND 3. Turn it into a list of words using .split()
words = paragraph.lower().split()    

#4 use a dictionary to count how often each word appears in the list of words
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print("print word count dictionary")
print(word_count)