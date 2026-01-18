import requests

def main():
    print ("Search the Art Institute of Chicago!")
    artist = input("Artist: ")

    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            {"q": artist} #q is a query search inplemented in the api
            )
        response.raise_for_status() #check if the request works as intended
    except requests.HTTPError:
        print("Couldnt complete the requests")
        return

    content = response.json() #convert response into a json object
    for h in content["data"]: #search each artwork in the key called data
        print(f"*{h["title"]}")


main()
