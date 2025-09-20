import json
import re
from fastapi import FastAPI, Query
import requests

app = FastAPI()

title = "Sabor Express API"
version = "1.0.0"
description = "API for managing restaurants and their data."
docs_url = "/docs"
data_source_url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"

    
@app.get("/restaurantes")
async def get_restaurantes(restaurante: str = Query(None)):
    response = requests.get(data_source_url)

    if response.status_code == 200:
        dados_json = response.json()

        if restaurante is None:
            return {'Dados': dados_json}
        
        dados_restaurante = []
        for item in dados_json:
            if limpar_nome_restaurante(item['Company']) == limpar_nome_restaurante(restaurante):
                dados_restaurante.append({
                    "item": item['Item'],
                    "price": item['price'],
                    "description": item['description']
                })
        
        if len(dados_restaurante) == 0:
            return {"message": "Restaurante não encontrado."}
        
        return {'Restaurante':restaurante,'Cardapio':dados_restaurante}
    else: 
        return {'Erro':f'{response.status_code} - {response.text}'}
    
def limpar_nome_restaurante(nome):
    # Remove espaços, acentos e caracteres especiais, deixa tudo minúsculo
    nome = nome.lower()
    nome = re.sub(r'[^\w]', '', nome)  # Remove tudo que não é letra ou número
    return nome