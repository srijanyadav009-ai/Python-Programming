import string


def analyze_sentence(sentence):
    # Remove punctuation and convert to lowercase
    cleaned = sentence.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()

    total_words = len(words)
    longest_word = max(words, key=len) if words else ""

    frequency = {}
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return total_words, longest_word, frequency


sentence = input("Enter a sentence: ")
count, longest, freq = analyze_sentence(sentence)

print("Number of words:", count)
print("Longest word:", longest)
print("Word frequency:")
for word, times in freq.items():
    print(f"  {word}: {times}")
