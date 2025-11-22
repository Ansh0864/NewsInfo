import requests

query = input("What type of news are you interested in today? ")
api = "pub_5c6f89148dcc4a25a8f0ec8240e6347e"

# --- 1. Get Latest News ---
print("\n--- Fetching Latest News ---\n")
latest_url = "https://newsdata.io/api/1/latest?apikey=" + api
print(f"Latest URL: {latest_url}")

r_latest = requests.get(latest_url)
data_latest = r_latest.json()

# NewsData.io API uses 'results' for articles in the /latest endpoint
if data_latest.get('status') == 'success' and 'results' in data_latest:
    articles = data_latest["results"]
    print(f"Found {len(articles)} latest articles.")
    for index, article in enumerate(articles):
        # Using .get() for keys to prevent potential KeyError on missing titles/URLs
        print(index + 1, article.get("title", "No Title Available"), article.get("link", "No URL Available"))
        print("\n****************************************\n")
else:
    print(f"Could not fetch latest news. API Status: {data_latest.get('status')}")
    print("API Response:", data_latest)

# --- 2. Get Specific News (Using Query) ---
print("\n--- Fetching Specific News (Query) ---\n")
specific_url = f"https://newsdata.io/api/1/news?apikey={api}&q={query}"
print(f"Specific URL: {specific_url}")

r_specific = requests.get(specific_url)
data_specific = r_specific.json()

# NewsData.io API uses 'results' for articles in the /news endpoint as well
if data_specific.get('status') == 'success' and 'results' in data_specific:
    articles = data_specific["results"]
    print(f"Found {len(articles)} articles for '{query}'.")
    for index, article in enumerate(articles):
        # Using .get() for keys to prevent potential KeyError on missing titles/URLs
        print(index + 1, article.get("title", "No Title Available"), article.get("link", "No URL Available"))
        print("\n----------------------------------------\n")
else:
    print(f"Could not fetch specific news for '{query}'. API Status: {data_specific.get('status')}")
    print("API Response:", data_specific)