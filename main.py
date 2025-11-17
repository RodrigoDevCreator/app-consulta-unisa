import sqlite3
from datetime import datetime

conn = sqlite3.connect('produtos.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    cliente TEXT NOT NULL,
    codigo_produto TEXT NOT NULL UNIQUE,
    tipo_aquecimento TEXT NOT NULL,
    resistencia TEXT NOT NULL
)
''')
conn.commit()

def cadastrar_produto():
    data = datetime.now().strftime("%Y-%m-%d")
    cliente = input("Cliente: ").strip()
    codigo_produto = input("Código do produto: ").strip()
    tipo_aquecimento = input("Tipo de aquecimento: ").strip()
    resistencia = input("Resistência: ").strip()

    try:
        cursor.execute('''
            INSERT INTO produtos (data, cliente, codigo_produto, tipo_aquecimento, resistencia)
            VALUES (?, ?, ?, ?, ?)
        ''', (data, cliente, codigo_produto, tipo_aquecimento, resistencia))
        conn.commit()
        print("\n Produto cadastrado com sucesso!\n")
    except sqlite3.IntegrityError:
        print("\n Código de produto já cadastrado!\n")

def consultar_produto():
    codigo = input("Digite o código do produto para consulta: ").strip()
    cursor.execute('''
        SELECT cliente, codigo_produto, tipo_aquecimento, resistencia
        FROM produtos
        WHERE codigo_produto = ?
    ''', (codigo,))
    resultado = cursor.fetchone()

    if resultado:
        print("\n=== Resultado da consulta ===")
        print(f"Cliente: {resultado[0]}")
        print(f"Código do produto: {resultado[1]}")
        print(f"Tipo de aquecimento: {resultado[2]}")
        print(f"Resistência: {resultado[3]}")
        print("==============================\n")
    else:
        print("\n Produto não encontrado.\n")

def menu():
    while True:
        print("=== APP CONSULTA ===")
        print("1 - Cadastrar produto")
        print("2 - Consultar produto")
        print("3 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            consultar_produto()
        elif opcao == '3':
            print("\nEncerrando o aplicativo. Até mais!\n")
            break
        else:
            print("\nOpção inválida! Tente novamente.\n")

if __name__ == "__main__":
    menu()
    conn.close()