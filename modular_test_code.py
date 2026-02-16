from tavily import TavilyClient
import os


def use_tavily():
    '''
    this is the example code for the using tavily and getting a response.
    '''
    # The client automatically detects the API key from the environment variable
    tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    # Perform a search
    response = tavily_client.search(query="Who is Leo Messi?")

    # Print the results
    for result in response['results']:
        print(f"Title: {result['title']}")
        print(f"URL: {result['url']}")
        print(f"Content: {result['content']}\n")
