import requests
import sys
import os

# Define the API endpoint for Chuck Norris jokes
JOKE_API_URL = "https://api.chucknorris.io/jokes/random"

def get_joke():
    """
    Fetches a random Chuck Norris joke from the API.

    Returns:
        str: A random Chuck Norris joke, or an error message if fetching fails.
    """
    try:
        response = requests.get(JOKE_API_URL)
        response.raise_for_status()  # Raise an exception for bad status codes
        joke_data = response.json()
        return joke_data.get("value", "Could not retrieve a joke. Please try again.")
    except requests.exceptions.RequestException as e:
        return f"Error fetching joke: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

def main():
    """
    The main function to run the Chuck Norris Joke CLI.
    Fetches and prints a joke to the console.
    """
    print("Fetching a Chuck Norris joke for you...")
    joke = get_joke()
    print("\n" + joke + "\n")

if __name__ == "__main__":
    main()