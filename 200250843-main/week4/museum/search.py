import requests

def get_artworks(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search", {"q": query, "limit": limit} #q is a query search inplemented in the api
            )
        response.raise_for_status() #check if the request works as intended
    except requests.HTTPError:
        print("Couldnt complete the requests")
        return []

    content = response.json()
    return [h["title"] for h in content.get("data", [])]
