class Config:
    """
    Configuration settings for the Chuck Norris Joke CLI application.
    """
    APP_NAME: str = "Chuck Norris Joke CLI"
    APP_VERSION: str = "1.0.0"

    # API Configuration
    # Base URL for the Chuck Norris Jokes API
    API_BASE_URL: str = "https://api.chucknorris.io"

    # Endpoint path for fetching a random joke
    # This path will be appended to API_BASE_URL
    API_RANDOM_JOKE_PATH: str = "/jokes/random"

    # Full URL for the random joke endpoint
    # Constructed from the base URL and the specific path
    API_RANDOM_JOKE_URL: str = f"{API_BASE_URL}{API_RANDOM_JOKE_PATH}"

    # HTTP request timeout in seconds
    # This is the maximum time to wait for a response from the API
    REQUEST_TIMEOUT_SECONDS: int = 10

    # User-Agent header for API requests
    # Identifies the client application to the API server
    USER_AGENT: str = f"{APP_NAME}/{APP_VERSION} (Python)"

    # Display settings
    # String to use as a separator in the console output
    OUTPUT_SEPARATOR: str = "=" * 50

    # Message displayed when an error occurs during API request
    ERROR_MESSAGE_API_FETCH: str = "Failed to fetch a joke. Please check your internet connection or try again later."

    # Message displayed when JSON parsing fails
    ERROR_MESSAGE_JSON_PARSE: str = "Failed to parse joke data. The API response might be malformed."

    # Message displayed when a joke is not found in the response
    ERROR_MESSAGE_JOKE_NOT_FOUND: str = "Could not find a joke in the API response."