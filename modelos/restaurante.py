#!/usr/bin/env python3
from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

class Restaurante:
    dados_restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.title()
        self._avaliacao = []
        self._cardapio = []
        self._ativo = False

        try:
            Restaurante.dados_restaurantes.append(self)
            print(f"{self.nome} cadastrado com sucesso!")
        except Exception as e:
            print(f"Erro ao cadastrar restaurante: {e}")
        
        
    def __str__(self):
        return(f"Restaurante: {self.nome} | Categoria: {self.categoria} | Status: {self.ativo} | Avaliações: {self.media_avaliacoes} | Cardápio: {len(self._cardapio)} itens adicionados ")
    
    @classmethod
    def listar_restaurantes(cls):
        i = 0
        print(f"{'ID':<5} | {'Nome':<20} | {'Categoria':<20} | {'Avaliações':<20} | {'Status':<10} ")
        print("-" * 82)
        
        for restaurante in cls.dados_restaurantes:
            i += 1
            print(f"{str(i).ljust(5)} | {restaurante.nome.ljust(20)} | {restaurante.categoria.ljust(20)} | {str(restaurante.media_avaliacoes).ljust(20)} | {restaurante.ativo}")


    def alterar_ativacao_restaurante(self):
        try:
            self._ativo = not self._ativo  # Alterna o estado de ativo/inativo
            print(f"Status do Restaurante '{self.nome}' alterado para {self.ativo} com sucesso!\n")
        except IndexError:
            print("Opção inválida. Por favor, tente novamente.")
    
    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'

    def adicionar_avaliacao(self, cliente, nota, comentario):
        if 0 <= nota <= 5:
            nova_avaliacao = Avaliacao(cliente, nota, comentario)
            self._avaliacao.append(nova_avaliacao)
            print(f"\nAvaliação adicionada: {nova_avaliacao.__str__()}")
        else:
            print("Nota inválida. A nota deve ser entre 0 e 5.")

    @property
    def media_avaliacoes(self): 
        if not self._avaliacao:
            return '-'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        return round(soma_das_notas / len(self._avaliacao),1)
    
    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)
            print(f"Item '{item._nome}' adicionado ao cardápio do restaurante '{self.nome}'.")
        else:
            print("Erro: não é um item de cardápio válido.")
    
    def exibir_cardapio(self):
        if not self._cardapio:
            print("O cardápio está vazio.")
            return
        
        for i, item in enumerate(self._cardapio, start=1):
            if hasattr(item,'descricao'):
                mensagem_prato = f'{i}. Nome: {item._nome} | Preço: R${item._preco:.2f} | Descrição: {item.descricao}'
                print(mensagem_prato)
            else:
                mensagem_bebida = f'{i}. Nome: {item._nome} | Preço: R${item._preco:.2f} | Tamanho: {item.tamanho}'
                print(mensagem_bebida)

        print("\nTotal de itens no cardápio:", len(self._cardapio)) 