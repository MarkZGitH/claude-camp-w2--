# Word Frequency Counter
# A simple text analysis tool, plain-Python single file version

# Import the string module to access common punctuation characters
import string
# Import os module to check if a file exists
import os


# ---------- Stop words (common English words with little analytical value) ----------

# Define a set of common stop words to filter out from results
STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were",
    "be", "been", "being", "have", "has", "had", "do", "does", "did",
    "to", "of", "in", "on", "at", "for", "with", "by", "from", "as",
    "it", "this", "that", "these", "those", "i", "you", "he", "she",
    "we", "they", "my", "your", "his", "her", "our", "their",
    "not", "no", "so", "if", "then", "than", "too", "very", "just",
    "will", "would", "can", "could", "should", "may", "might"
}


# ---------- Text cleaning ----------

# Clean raw text and split it into a list of lowercase words
def clean_text(text):
    # Convert all characters to lowercase for case-insensitive counting
    text = text.lower()

    # Replace every punctuation character with a space
    # string.punctuation contains: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    for ch in string.punctuation:
        text = text.replace(ch, " ")

    # Split the text by whitespace (handles spaces, tabs, newlines automatically)
    words = text.split()

    # Filter out tokens that contain digits (e.g. "2026", "v3")
    # Keep only tokens made of letters
    clean_words = []
    for w in words:
        if w.isalpha():
            clean_words.append(w)

    return clean_words


# ---------- Word counting ----------

# Count word occurrences and return a dictionary
def count_words(words, filter_stop_words):
    # Initialize an empty dictionary to store word -> count
    counter = {}

    # Loop through every word in the list
    for word in words:
        # Skip the word if stop word filter is on and the word is a stop word
        if filter_stop_words and word in STOP_WORDS:
            continue

        # If the word is already in the dictionary, add 1 to its count
        # Otherwise create a new entry starting from 1
        if word in counter:
            counter[word] = counter[word] + 1
        else:
            counter[word] = 1

    return counter


# ---------- Statistics ----------

# Calculate and display summary statistics about the text
def show_stats(all_words, counter):
    # Total word count is the length of the cleaned word list
    total_words = len(all_words)

    # Unique word count is the number of keys in the counter dictionary
    unique_words = len(counter)

    # Calculate average word length (handle empty input safely)
    if total_words == 0:
        avg_length = 0
    else:
        # Sum the length of every word, then divide by total count
        total_length = 0
        for w in all_words:
            total_length = total_length + len(w)
        avg_length = total_length / total_words

    # Print the summary in a clean format
    print("")
    print("--- Summary ---")
    print("Total words:       " + str(total_words))
    print("Unique words:      " + str(unique_words))
    print("Average word length: " + str(round(avg_length, 2)))


# ---------- Top N display ----------

# Sort the counter by count (descending) and show the top N results
def show_top(counter, n, total_words):
    # If no words to show, give a friendly message
    if len(counter) == 0:
        print("No words to display after filtering.")
        return

    # Sort dictionary items by count in descending order
    # items() returns pairs like ("hello", 3); we sort by the second value
    sorted_items = sorted(counter.items(), key=lambda pair: pair[1], reverse=True)

    # Slice the first n items from the sorted list
    top_items = sorted_items[:n]

    # Print a header for the table
    print("")
    print("--- Top " + str(n) + " Words ---")
    print("Rank  Word                 Count    Percentage")
    print("----  -------------------  -------  ----------")

    # Loop through the top items and print each row aligned
    rank = 1
    for pair in top_items:
        word = pair[0]
        count = pair[1]

        # Calculate percentage based on total words in the original text
        # Use total_words (before filtering) so percentage reflects the full text
        if total_words == 0:
            percentage = 0
        else:
            percentage = (count / total_words) * 100

        # Format each column with fixed width using ljust / rjust for alignment
        rank_str = str(rank).ljust(4)
        word_str = word.ljust(19)
        count_str = str(count).rjust(7)
        pct_str = (str(round(percentage, 2)) + "%").rjust(10)

        print(rank_str + "  " + word_str + "  " + count_str + "  " + pct_str)
        rank = rank + 1


# ---------- Input methods ----------

# Read text directly from console (single-line input)
def input_from_console():
    print("")
    print("Please type or paste your text below, then press Enter:")
    text = input("> ")
    return text


# Read text from a .txt file on disk
def input_from_file():
    print("")
    file_path = input("Enter the path to your .txt file: ").strip()

    # Remove surrounding quotes if user dragged a file into the terminal
    # (macOS/Linux often wrap dragged paths in single quotes)
    if file_path.startswith("'") and file_path.endswith("'"):
        file_path = file_path[1:-1]
    if file_path.startswith('"') and file_path.endswith('"'):
        file_path = file_path[1:-1]

    # Check if the file exists before trying to read it
    if not os.path.exists(file_path):
        print("File not found. Please check the path and try again.")
        return None

    # Check the file extension is .txt (basic safety check)
    if not file_path.lower().endswith(".txt"):
        print("Only .txt files are supported. For Word or PDF files,")
        print("please save them as plain text (.txt) first.")
        return None

    # Try to read the file content with UTF-8 encoding
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        print("File loaded successfully.")
        return text
    except Exception as e:
        # Catch any reading error and show a friendly message
        print("Could not read the file: " + str(e))
        return None


# ---------- Main analysis flow ----------

# Run the full analysis pipeline on a given text
def analyse_text(text):
    # Step 1: clean the text into a list of words
    all_words = clean_text(text)

    # If text has no usable words, exit early
    if len(all_words) == 0:
        print("No words found in the input. Please try again with different text.")
        return

    # Step 2: ask the user whether to filter stop words
    print("")
    print("Filter out common stop words (the, a, is, and, of, etc.)?")
    print("1. Yes (recommended for meaningful results)")
    print("2. No (show all words)")
    choice = input("Choose option: ").strip()

    # Default to filtering if input is invalid
    filter_stop = True
    if choice == "2":
        filter_stop = False

    # Step 3: build the word counter dictionary
    counter = count_words(all_words, filter_stop)

    # Step 4: show summary statistics (based on the full cleaned word list)
    show_stats(all_words, counter)

    # Step 5: show the top 10 words
    show_top(counter, 10, len(all_words))


# ---------- Main CLI loop ----------

# Main function: show menu and handle user choices
def main():
    print("=== Word Frequency Counter ===")
    print("A simple English text analysis tool.")

    # Keep showing the menu until the user chooses to quit
    while True:
        print("")
        print("--- Menu ---")
        print("1. Enter text directly")
        print("2. Read from a .txt file")
        print("0. Quit")

        choice = input("Choose option: ").strip()

        # Dispatch based on user choice
        if choice == "1":
            text = input_from_console()
            if text.strip() != "":
                analyse_text(text)
            else:
                print("Empty input. Please try again.")
        elif choice == "2":
            text = input_from_file()
            # Only analyse if file was loaded successfully
            if text is not None:
                analyse_text(text)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option, please try again.")


# Standard Python entry point: only run main() when this file is executed directly
if __name__ == "__main__":
    main()