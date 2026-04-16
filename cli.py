import requests

def get_chuck_norris_joke():
    """Fetches a random Chuck Norris joke from the official API."""
    try:
        response = requests.get("https://api.chucknorris.io/jokes/random")
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        return data.get("value", "Could not fetch a joke. Try again later!")
    except requests.exceptions.RequestException as e:
        return f"An error occurred while fetching the joke: {e}"

def main():
    """The main function to run the Chuck Norris Joke CLI."""
    print("Fetching a Chuck Norris joke for you...\n")
    joke = get_chuck_norris_joke()
    print(joke)
    print("\nThat's all folks!")

if __name__ == "__main__":
    main()