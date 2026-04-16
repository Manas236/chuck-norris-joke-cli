def format_joke(joke: str, width: int = 70) -> str:
    """
    Formats a given joke string to fit within a specified width without using textwrap.

    Args:
        joke: The joke string to format.
        width: The maximum width for each line of the formatted joke.
               Defaults to 70 characters.

    Returns:
        A string containing the formatted joke, with lines wrapped to the
        specified width.
    """
    if not isinstance(joke, str):
        return "Invalid joke format. Please provide a string."

    words = joke.split()
    formatted_lines = []
    current_line = ""

    for word in words:
        # Check if adding the current word to the current line exceeds the width
        if len(current_line) + len(word) + 1 <= width:
            if current_line:
                current_line += " " + word
            else:
                current_line = word
        else:
            # If the current line is not empty, add it to the formatted lines
            if current_line:
                formatted_lines.append(current_line)
            # Start a new line with the current word
            current_line = word

    # Add the last remaining line if it's not empty
    if current_line:
        formatted_lines.append(current_line)

    return "\n".join(formatted_lines)

if __name__ == '__main__':
    # Example usage:
    sample_joke = "Chuck Norris doesn't do things because he planned them. Things happen because Chuck Norris exists."
    formatted_joke = format_joke(sample_joke)
    print("--- Formatted Joke ---")
    print(formatted_joke)
    print("-" * 22)

    print("\n--- Formatted Joke (narrower width) ---")
    formatted_joke_narrow = format_joke(sample_joke, width=40)
    print(formatted_joke_narrow)
    print("-" * 40)

    print("\n--- Handling non-string input ---")
    invalid_input_result = format_joke(12345)
    print(invalid_input_result)