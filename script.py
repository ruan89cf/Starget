
import requests
from bs4 import BeautifulSoup

url = "https://nerdin.com.br/vagas.php"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)
print(response.text)


#tratamento de dados
vagas = [ "analista de sistemas", "engenheiro de software", "ciência da computação"]
modalidadeTrabalho = [ "homeOffice", "presencial", "semiPresencial"]
profissional = [ "Estágio",  "Junior", "Dev" ]





