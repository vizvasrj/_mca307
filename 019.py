from myprint import print

def count_word_frequency(paragraph):
    paragraph = paragraph.lower()
    punctuations = ".,!?;:"
    for char in punctuations:
        paragraph = paragraph.replace(char, "")
    words = paragraph.split()
    frequency_dict = {}
    for word in words:
        if word in frequency_dict:
            frequency_dict[word] += 1
        else:
            frequency_dict[word] = 1
    return frequency_dict

text = "python is great. python is easy to learn! " \
"learning python is fun."
result = count_word_frequency(text)

print("original text:")
print(text)
print("word frequencies:")
print(result)