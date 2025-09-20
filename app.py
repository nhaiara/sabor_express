#!/usr/bin/env python3
import json
import os
import re
import requests

os.system('clear')

url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
response = requests.get(url)

def limpar_nome(nome):
    # Remove espaços, acentos e caracteres especiais, deixa tudo minúsculo
    nome = nome.lower()
    nome = re.sub(r'[^\w]', '', nome)  # Remove tudo que não é letra ou número
    return nome

if response.status_code == 200:
    print("Dados obtidos com sucesso!")
    dados_json = response.json()

    dados_restaurante = {}

    for item in dados_json: 
        nome_do_restaurante = item['Company']
        if nome_do_restaurante not in dados_restaurante:
            dados_restaurante[nome_do_restaurante] = []

        dados_restaurante[nome_do_restaurante].append({
            "item": item['Item'],
            "price": item['price'],
            "description": item['description']
        })

    print("Total de restaurantes encontrados:", len(dados_restaurante))
    print("Total de itens por restaurante:", {k: len(v) for k, v in dados_restaurante.items()})
    print("Salvando dados em arquivos JSON...") 
else:
    print("Erro ao obter dados:", response.status_code)
    exit()

# Criar diretório para armazenar os arquivos JSON
os.makedirs('restaurantes', exist_ok=True) 
for nome_do_restaurante, dados in dados_restaurante.items():
    nome_do_arquivo = f'{limpar_nome(nome_do_restaurante)}.json'
    with open('restaurantes/'+nome_do_arquivo,'w') as arquivo_restaurante:
        json.dump(dados,arquivo_restaurante,indent=4)
    print(f"Arquivo {nome_do_arquivo} salvo com sucesso!")

print("\n\nTodos os arquivos foram salvos com sucesso e estão disponiveis na api '/restaurantes' para consulta.")