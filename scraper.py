import requests
from bs4 import BeautifulSoup

url = "https://example.com"

reponse = requests.get(url)

soup = BeautifulSoup(reponse.text, "html.parser")

print("Titre de la page :")
print(soup.title.string)