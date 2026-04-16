import urllib.request
import urllib.error
import json

# The Chuck Norris Jokes API endpoint
CHUCK_NORRIS_API_URL = "https://api.chucknorris.io/jokes/random"

class APIError(Exception):
    """Custom exception for API-related errors."""
    pass

def fetch_random_joke() -> str:
    """
    Fetches a random Chuck Norris joke from the public Chuck Norris Jokes API.

    This function makes an HTTP GET request to the predefined API endpoint,
    parses the JSON response, and extracts the joke text. It handles various
    potential errors, including network issues, HTTP errors, and problems
    with JSON parsing or missing data.

    Returns:
        str: The fetched Chuck Norris joke text.

    Raises:
        APIError: If there's any issue fetching the joke, such as network
                  problems, non-200 HTTP status codes, invalid JSON response,
                  or if the expected joke 'value' is missing from the response.
    """
    try:
        # Make the HTTP GET request to the API.
        # A timeout is set to prevent the script from hanging indefinitely
        # if the API server is slow or unresponsive.
        # Note: The 'ssl' import and context creation have been removed
        # as per the error message. This means SSL certificate verification
        # will be handled by the default system context, which is generally
        # more secure than bypassing it.
        with urllib.request.urlopen(CHUCK_NORRIS_API_URL, timeout=10) as response:
            status_code = response.getcode()
            if status_code != 200:
                # If the HTTP status code is not 200 (OK), raise an APIError.
                raise APIError(f"API request failed with status code: {status_code}")

            # Read the entire response body.
            # It's typically returned as bytes, so decode it to a UTF-8 string.
            response_body = response.read().decode('utf-8')

            # Parse the JSON string into a Python dictionary.
            joke_data = json.loads(response_body)

            # The actual joke text is expected to be under the 'value' key.
            joke_text = joke_data.get('value')

            if not joke_text:
                # If the 'value' key is missing or empty, raise an APIError.
                raise APIError("Joke 'value' not found or is empty in API response.")

            return joke_text

    except urllib.error.URLError as e:
        # Handles network-related errors (e.g., no internet connection, DNS failure,
        # or if the URL is malformed) or timeout errors.
        # We check for 'reason' which provides more context for URLError.
        if hasattr(e, 'reason'):
            raise APIError(f"Network error: {e.reason}") from e
        else:
            raise APIError(f"Unknown network error occurred: {e}") from e
    except urllib.error.HTTPError as e:
        # Handles specific HTTP errors like 404 (Not Found), 500 (Internal Server Error)
        # after the connection has been established but the server returned an error code.
        raise APIError(f"HTTP error occurred: {e.code} - {e.reason}") from e
    except json.JSONDecodeError as e:
        # Handles cases where the API response body is not valid JSON.
        raise APIError(f"Failed to decode JSON response from API: {e}") from e
    except TimeoutError:
        # Explicitly catch TimeoutError if urllib.request.urlopen raises it directly.
        # (Note: sometimes wrapped in URLError, sometimes direct).
        raise APIError("API request timed out: The server took too long to respond.")
    except Exception as e:
        # This is a broad catch-all for any other unexpected errors.
        # It's good practice in production code to log these specific errors for debugging.
        raise APIError(f"An unexpected error occurred while fetching the joke: {e}") from e