from dataclasses import dataclass
import os

os.system('cls')

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

lista_clientes = []

# Lendo um arquivo.
arquivo = 'dados_clientes.csv'
with open(arquivo, 'r') as arquivo_clientes:
    next(arquivo_clientes)  # <-- ADICIONE ISSO se o CSV tiver título na 1ª linha
    for linha in arquivo_clientes:
        if not linha.strip():  # <-- ADICIONE ISSO para ignorar linhas vazias
            continue
    nome, idade, altura = linha.strip().split(',')
    lista_clientes.append(
        Clientes(nome=nome, idade=int(idade), altura=float(altura))
    )

print('\nExibindo dados dos clientes: ')
for cliente in lista_clientes:
    print(f'Nome: {cliente.nome}')
    print(f'Idade: {cliente.idade} ')
    print(f'Altura: {cliente.altura}')
    print('==========================')