import json
import os

alunos = []

ARQUIVO_DADOS = "alunos.json"

def salvar_dados():
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        json.dump(alunos, f, ensure_ascii=False, indent=4)

def carregar_dados():
    global alunos
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
            alunos = json.load(f)

def adicionar_aluno():
    nome = input("Nome do Aluno: ")
    idade = input("Idade do aluno: ")
    turma = input("Turma do aluno: ")
    aluno = {'nome': nome, 'idade': idade, 'turma': turma}
    alunos.append(aluno)
    salvar_dados()
    print("Aluno adicionado com sucesso!\n")

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.\n")
        return
    for i, aluno in enumerate(alunos, 1):
        print(f"{i}. Nome: {aluno['nome']}, Idade: {aluno['idade']}, Turma: {aluno['turma']}")
    print()

def procurar_aluno():
    nome_procura = input("Digite o nome do aluno para procurar: ")
    encontrados = [a for a in alunos if nome_procura.lower() in a['nome'].lower()]
    if encontrados:
        for aluno in encontrados:
            print(f"Nome: {aluno['nome']}, Idade: {aluno['idade']}, Turma: {aluno['turma']}")
    else:
        print("Nenhum aluno encontrado com esse nome.")
    print()

def menu():
    carregar_dados()
    while True:
        print("1. Adicionar aluno")
        print("2. Listar alunos")
        print("3. Procurar aluno")
        print("4. Sair")
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Por favor, digite um número válido.\n")
            continue

        if opcao == 1:
            adicionar_aluno()
        elif opcao == 2:
            listar_alunos()
        elif opcao == 3:
            procurar_aluno()
        elif opcao == 4:
            print("Encerrando o programa....")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

menu()
