# Name: Josh
# Date: 2026-04-18
# Submission Date: [Submission Due Date]
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import re
from collections import Counter
import matplotlib.pyplot as plt
 
# MAKE EDITS TO THIS FUNCTION
def generate_word_frequency(file_path):
    """
    Reads a text file, generates a dictionary of word occurrences.
 
    Args:
        file_path (str): The path to the text file.
 
    Returns:
        dict: A dictionary where keys are words and values are their counts.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            # Read the file and convert to lowercase here
            text = file.read().lower()

            # Remove punctuation and split into words here
            text = re.sub(r"[^\w\s]", "", text)
            words = text.split()

            stop_words = {
                "the", "a", "i", "to", "it", "of", "this", "that", "and", "is",
                "in", "you", "im", "have", "on", "for", "so", "are", "but", "do",
                "if", "with", "what", "we", "he", "she", "they", "them", "our",
                "us", "was", "were", "at", "as", "an", "or", "from", "all", "your",
                "his", "her", "their", "then", "there", "here", "when", "where",
                "who", "how", "why", "will", "would", "could", "should", "had",
                "has", "did"
            }
            filtered_words = [word for word in words if word not in stop_words and len(word) > 1]

            # Create a variable word_counts that is a dictionary containing the word and total count
            word_counts = Counter(filtered_words)
 
            # Example: {'bees': 57, 'can': 57, 'not': 54, 'just': 54, 'know': 53, 'me': 52, 'my': 52, 'be': 51}
 
            return word_counts
    except FileNotFoundError:
        print(f"Error: File not found at '{file_path}'")
        return None
 
# DO NOT CHANGE ANY CODE HERE
def display_top_n_histogram(word_counts, top_w=20):
    """
    Displays the top 20 word occurrences in a histogram.
 
    Args:
        word_counts (dict): A dictionary of word counts.
        top_n (int, optional): The number of top words to display. Defaults to 20.
    """
    if not word_counts:
        print("No word counts to display.")
        return
 
    most_common = word_counts.most_common(top_w)
    words = [item[0] for item in most_common]
    counts = [item[1] for item in most_common]
 
    plt.figure(figsize=(12, 6))
    plt.bar(words, counts)
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.title(f"Top {top_w} Word Occurrences")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()
 
# Will ask for file path once called directly.
# Place the txt file within the same directory as your python file.
# When prompted to provide the path, simple type the file's name and path.
# Ex: Enter the path to the text file: script.txt
if __name__ == "__main__":
    file_path = input("Enter the path to the text file: ")
    word_frequency = generate_word_frequency(file_path)
 
    if word_frequency:
        display_top_n_histogram(word_frequency)
