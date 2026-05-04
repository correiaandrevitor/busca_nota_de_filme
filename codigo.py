import requests

def pegar_nota_de_filme():
    nome_do_filme = input("Escolha um filme: ")
    api_key = "SUA_API_KEY_AQUI"
    
    url = f"http://www.omdbapi.com/?t={nome_do_filme.replace(' ', '+')}&apikey={api_key}"
    response = requests.get(url)
    data = response.json()
    
    if data["Response"] == "True":
        nota = data.get('imdbRating', 'N/D')
        print(f"A nota do filme no IMDb '{nome_do_filme}' é {nota}")
    else:
        print(f"Filme '{nome_do_filme}' desconhecido!")
