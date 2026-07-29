# import requests
# API_URL = "XEUperF9UpgVHjIKAiFmhrnfjcf4dk1Gfx8eoihG"

# url = f"https://api.nasa.gov/planetary/apod?api_key={API_URL}"
# response = requests.get(url)
# if response.status_code == 200:
#     data = response.json()

#     print("\n===== NASA Astronomy Picture =====")
#     print("Title:", data["title"])
#     print("Date:", data["date"])
#     print("Copyright:", data.get("copyright", "N/A"))
#     print("Image URL:", data["url"])
# else:
#     print("Error:", response.status_code, response.text)
#     print(response.text)

import requests
ACCESS_KEY = "imFet9U1dkF1oai16sDegNiu8UcEAd5RR2D9KDsXtGk"
query=input("Enter a search query for images: ")
url = f"https://api.unsplash.com/search/photos?query={query}&client_id={ACCESS_KEY}"
params = {
    "query": query,
    "client_id": ACCESS_KEY,
    "per_page": 5
}
response = requests.get(url, params=params)
data = response.json()
print(f"\n===== Unsplash Image Search Results for '{query}' =====")
for image in data["results"]:
    print("Image URL:", image["urls"]["regular"])
    print("Photographer:", image["user"]["name"])
    print("Description:", image.get("description", "N/A"))
    print("-" * 40)