import re
from collections import defaultdict, Counter

TRAINING_SENTENCES = [
    "I am learning Python.",
    "I am learning Java.",
    "I am learning artificial intelligence.",
    "Python is a programming language.",
    "Java is an object oriented programming language.",
    "Artificial intelligence is changing the world.",
    "I like learning new technologies.",
    "Students are learning computer science.",
    "Computer science is an interesting subject.",
    "Python is easy to learn."
]

def tokenize(sentence):
    """Convert a sentence into lowercase words."""
    return re.findall(r"[a-zA-Z']+", sentence.lower())

def train_model(sentences):
    """Build a simple word-pair model from all training sentences."""
    next_words = defaultdict(Counter)

    for sentence in sentences:
        words = tokenize(sentence)
        for current_word, next_word in zip(words, words[1:]):
            next_words[current_word][next_word] += 1

    return next_words

def predict_next_word(text, model):
    """Predict a likely next word using the last word typed."""
    words = tokenize(text)

    if not words:
        return []

    last_word = words[-1]
    suggestions = model.get(last_word)

    if not suggestions:
        return []

    return suggestions.most_common(3)

def main():
    model = train_model(TRAINING_SENTENCES)

    print("=" * 48)
    print("       NEXT WORD PREDICTION SYSTEM")
    print("=" * 48)
    print("This program learns from multiple example sentences.")
    print("\nTraining sentences:")
    for sentence in TRAINING_SENTENCES:
        print("-", sentence)

    print("\nType a sentence and press Enter.")
    print("Type 'exit' to close the program.\n")

    while True:
        user_text = input("Enter text: ").strip()

        if user_text.lower() == "exit":
            print("Thank you for using Next Word Prediction!")
            break

        predictions = predict_next_word(user_text, model)

        if predictions:
            print("Suggested next words:")
            for word, count in predictions:
                print(f"  {word} (observed {count} time(s))")
        else:
            print("No prediction found. Try words such as 'I', 'am', 'Python', or 'learning'.")

        print()

if __name__ == "__main__":
    main()
    