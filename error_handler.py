import sys

def handle_api_error(error_message: str):
    """
    Handles errors that occur during API interaction.

    Args:
        error_message: A descriptive string of the error that occurred.
    """
    print(f"Error: Could not fetch Chuck Norris joke. {error_message}", file=sys.stderr)
    sys.exit(1)

def handle_parsing_error(error_message: str):
    """
    Handles errors that occur during JSON parsing.

    Args:
        error_message: A descriptive string of the error that occurred during parsing.
    """
    print(f"Error: Could not parse joke data. {error_message}", file=sys.stderr)
    sys.exit(1)

def handle_network_error(error_message: str):
    """
    Handles general network-related errors.

    Args:
        error_message: A descriptive string of the network error.
    """
    print(f"Error: A network issue occurred. {error_message}", file=sys.stderr)
    sys.exit(1)

def handle_unexpected_error(error: Exception):
    """
    Handles any other unexpected exceptions.

    Args:
        error: The exception object that was caught.
    """
    print(f"An unexpected error occurred: {error}", file=sys.stderr)
    sys.exit(1)