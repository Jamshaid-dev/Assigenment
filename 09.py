
def count_words(sentence):
    words = sentence.lower().split()
    word_count = {}
    
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
            
    return word_count
print(count_words("The cat and the dog and the bird"))