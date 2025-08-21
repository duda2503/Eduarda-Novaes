import requests
from bs4 import BeautifulSoup

# URL do site
url = 'https://sp.senai.br/unidade/santanadeparnaiba/'

# Fazendo a requisição HTTP
response = requests.get(url)

# Verifica se a requisição foi bem sucedida
if response.status_code == 200:
    # Criando o objeto BeautifulSoup para parsear o HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Encontrando a tag <h1>
    h1_tag = soup.find('h1')
    
    if h1_tag:
        print('Conteúdo da tag <h1>:', h1_tag.text.strip())
    else:
        print('Tag <h1> não encontrada.')
else:
    print(f'Erro ao acessar o site. Código HTTP: {response.status_code}')