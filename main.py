import re
# Import the list of words from the separate file
from words import WORDS_TO_CHECK

def find_all_banned_words(text_content, banned_words_list):
    """
    Finds all unique banned words present in the text content.
    Returns: A set of unique banned words found in the text.
    """
    # Create the robust pattern with word boundaries and ignore case
    word_pattern_core = '|'.join(re.escape(word) for word in banned_words_list)
    full_pattern = r"\b(" + word_pattern_core + r")\b"

    # Use re.findall to get a list of all matching strings
    found_words_list = re.findall(full_pattern, text_content, flags=re.IGNORECASE)

    # Convert the list to a set to get only unique words, then normalize case
    unique_found_words = set(word.lower() for word in found_words_list)

    return unique_found_words

# --- Example Usage ---

paper_text = input("Paper Text: ")

# The list of words is automatically accessed via the imported variable
found = find_all_banned_words(paper_text, WORDS_TO_CHECK)

print(f"Checking for {len(WORDS_TO_CHECK)} banned words.")
print("-" * 40)

if found:
    print("!!! BANNED WORDS ALERT !!!")
    print(f"The following unique banned words were found: {found}")
else:
    print("Scan complete: No banned words found.")
