import argparse
import requests

class ArgumentParser:
    """
    Parses command-line arguments for the Chuck Norris Joke CLI.
    """

    def __init__(self):
        self.parser = argparse.ArgumentParser(
            description="A command-line interface tool that fetches random Chuck Norris jokes from a public API."
        )
        self._add_arguments()

    def _add_arguments(self):
        """
        Adds the necessary command-line arguments.
        """
        self.parser.add_argument(
            "-c", "--count",
            type=int,
            default=1,
            help="Number of jokes to fetch. Default is 1."
        )
        self.parser.add_argument(
            "-q", "--query",
            type=str,
            help="Search for jokes containing a specific word or phrase."
        )

    def parse_args(self):
        """
        Parses the command-line arguments and returns them.
        """
        return self.parser.parse_args()

if __name__ == '__main__':
    # Example usage of the ArgumentParser class
    arg_parser = ArgumentParser()
    args = arg_parser.parse_args()

    print(f"Number of jokes requested: {args.count}")
    if args.query:
        print(f"Query term: {args.query}")

    # In a real application, you would use these args to fetch jokes.
    # For demonstration purposes, we are just printing them.
    try:
        if args.query:
            url = f"https://api.chucknorris.io/jokes/search?query={args.query}"
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for bad status codes
            data = response.json()
            if data['result']:
                print("\n--- Found Jokes ---")
                for i, joke_data in enumerate(data['result'][:args.count]):
                    print(f"{i+1}. {joke_data['value']}")
            else:
                print(f"\nNo jokes found matching '{args.query}'.")
        else:
            url = f"https://api.chucknorris.io/jokes/random"
            for _ in range(args.count):
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                print(f"\n{data['value']}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching jokes from API: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")