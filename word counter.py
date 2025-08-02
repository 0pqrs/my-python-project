def word_counter(text):
    words = text.split()
    return len(words)

# Example usage
input_text = "AI and Machine Learning are shaping the future."
print("Word Count:", word_counter(input_text))
