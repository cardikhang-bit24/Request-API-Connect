import requests
base_url = "https://pokeapi.co/api/v2/"
def pokemon_get_infor(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Data didn't retrieve {response.status_code}")
pokemon_name = "pikachu"
pokemon_infor= pokemon_get_infor(pokemon_name)
if pokemon_infor:
    print(f"{pokemon_infor["name"]}")
    print(f"{pokemon_infor["id"]}")
    print(f"{pokemon_infor["height"]}")
    print(f"{pokemon_infor["weight"]}")
