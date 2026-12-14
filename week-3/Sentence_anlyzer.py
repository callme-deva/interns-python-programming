def sentence_info(sentence):
    words = sentence.split()
    total_words = len(words)

    longest_word = ""
    word_count = {}

    for word in words:
        # Check for longest word
        if len(word) > len(longest_word):
            longest_word = word

        # Count how many times each word appears
        w = word.lower()
        if w in word_count:
            word_count[w] = word_count[w] + 1
        else:
            word_count[w] = 1

    return total_words, longest_word, word_count

text = input("Enter a sentence: ")
total, longest, counts = sentence_info(text)

print("Number of words:", total)
print("Longest word:", longest)
print("Word frequency:")
for k in counts:
    print(k, ":", counts[k])