import csv
import os
from datetime import datetime

ARQUIVO_USUARIOS = "usuarios.csv"
ARQUIVO_HISTORICO = "historico.csv"

# ======== FUNÇÃO: Arquivar Resultado ========
def salvar_resultado(email, score):
    
    with open(ARQUIVO_HISTORICO, "a", newline="") as f:
        writer = csv.writer(f)
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        writer.writerow([email, score, data_hora])

# ======== FUNÇÃO: Mostrar Resultado ========
def mostrar_historico(email):
    
    if not os.path.exists(ARQUIVO_HISTORICO):
        return None

    ultimo_score = None
    with open(ARQUIVO_HISTORICO, "r", newline="") as f:
        leitor = csv.reader(f)
        for linha in leitor:
            if linha and linha[0] == email:
                ultimo_score = (linha[1], linha[2])  # (score, data)

    if ultimo_score:
        print(f"\nÚltimo EcoScore registrado: {ultimo_score[0]} (em {ultimo_score[1]})")
    else:
        print("\nNenhum histórico encontrado para este usuário.")

# ======== FUNÇÃO: CADASTRAR USUÁRIO ========
def cadastrar_usuario():
    print("------------ Cadastro ------------")
    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")

    # Cria o arquivo se não existir
    if not os.path.exists(ARQUIVO_USUARIOS):
        with open(ARQUIVO_USUARIOS, "w", newline="") as f:
            escritor = csv.writer(f)
            escritor.writerow(["nome", "email", "senha"])

    # Verifica se o e-mail já existe
    with open(ARQUIVO_USUARIOS, "r", newline="") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            if linha["email"] == email:
                print("Erro: este e-mail já foi cadastrado anteriormente.\n")
                return

    # Adiciona novo usuário
    with open(ARQUIVO_USUARIOS, "a", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow([nome, email, senha])
    print("Cadastro realizado com sucesso!\n")


# ======== FUNÇÃO: LOGIN USUÁRIO ========
def login_usuario():
    print("------------ Login ------------")
    email_usuario = input("E-mail: ")
    senha_usuario = input("Senha: ")

    if not os.path.exists(ARQUIVO_USUARIOS):
        print("Nenhum usuário cadastrado ainda.\n")
        return False

    with open(ARQUIVO_USUARIOS, "r", newline="") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            if linha["email"] == email_usuario and linha["senha"] == senha_usuario:
                print("Login realizado com sucesso!\n")
                return email_usuario

    print("Erro: e-mail ou senha incorretos.\n")
    return False


# ======== FUNÇÃO: QUESTIONÁRIO ========
def questionario():
    print("------------ Questionário ------------")

    while True:
        try:
            vazamentos = int(input("você verifica vazamentos em casa com frequência?(1-Sim / 2-Não): "))
            if vazamentos in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")
    
    print("você usa balde ou mangueira para lavar o carro?")
    print("1-balde | 2-mangueira")
    while True:
        try:
            carro = int(input("escolha: "))
            if carro in  [1, 2]:
                break
            else:
                print("Digite apenas 1 para Balde ou 2 para Mangueira.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")    
            
    while True:
        try:
            dentes = int(input("Você fecha a torneira ao escovar os dentes? (1-Sim / 2-Não): "))
            if dentes in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")

    print("\nQual meio de transporte você mais usa no dia?")
    print("1-Carro combustão | 2-Carro elétrico | 3-Transporte público | 4-A pé | 5-Bicicleta")
    while True:
        try:
            transporte = int(input("Escolha: "))
            if transporte in [1, 2, 3, 4, 5]:
                break
            else:
                print("Escolha um número entre 1 e 5.")
        except ValueError:
            print("Entrada inválida. Digite um número de 1 a 5.")

    while True:
        try:
            lixo = int(input("\nVocê separa o lixo reciclável do orgânico? (1-Sim / 2-Não): "))
            if lixo in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")

    while True:
        try:
            doar = int(input("você costuma doar roupas, brinquedos e moveis ao invés de jogar fora? (1-Sim / 2-Não): "))
            if doar in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")        

    print("\nQual tipo de iluminação predomina na sua casa?")
    print("1-Incandescente | 2-Fluorescente | 3-LED | 4-Mistura | 5-Luz solar")
    while True:
        try:
            iluminacao = int(input("Escolha: "))
            if iluminacao in [1, 2, 3, 4, 5]:
                break
            else:
                print("Escolha um número entre 1 e 5.")
        except ValueError:
            print("Entrada inválida. Digite um número de 1 a 5.")

    while True:
        try:
            luz = int(input("você aproveita a luz natural durante o dia para evitar ascender luzes em certos ambientes? (1-Sim / 2-Não):"))
            if luz in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")        

    while True:
        try:
            oleo = int(input("\nVocê separa o óleo de cozinha para descarte? (1-Sim / 2-Não): "))
            if oleo in [1, 2]:
                break
            else:
                print("Digite apenas 1 para Sim ou 2 para Não.")
        except ValueError:
            print("Entrada inválida. Digite apenas números 1 ou 2.")

    return dentes, transporte, lixo, iluminacao, oleo, vazamentos, carro, luz, doar


# ======== FUNÇÃO: PONTUAÇÃO ========
def pontuacao(dentes, transporte, lixo, iluminacao, oleo, vazamentos, carro, luz, doar):
    
    Pontuacao_dentes = Pontuacao_transporte = Pontuacao_lixo = Pontuacao_iluminacao = Pontuacao_oleo = 0
    Pontuacao_vazamentos = Pontuacao_carro = Pontuacao_luz = Pontuacao_doar = 0

    if dentes == 1:
        Pontuacao_dentes = 100

    if vazamentos == 1:
        Pontuacao_vazamentos = 100

    if carro == 1:
        Pontuacao_carro = 100
    elif carro == 2:
        Pontuacao_carro = 0

    if luz == 1:
        Pontuacao_luz = 100

    if doar == 1:
        Pontuacao_doar = 100

    if transporte == 1:
        Pontuacao_transporte = 0
    elif transporte == 2:
        Pontuacao_transporte = 50
    elif transporte == 3:
        Pontuacao_transporte = 70
    elif transporte in [4, 5]:
        Pontuacao_transporte = 100

    if lixo == 1:
        Pontuacao_lixo = 100

    if iluminacao == 1:
        Pontuacao_iluminacao = 0
    elif iluminacao == 2:
        Pontuacao_iluminacao = 60
    elif iluminacao == 3:
        Pontuacao_iluminacao = 100
    elif iluminacao == 4:
        Pontuacao_iluminacao = 80
    elif iluminacao == 5:
        Pontuacao_iluminacao = 100

    if oleo == 1:
        Pontuacao_oleo = 100

    EcoScore = (
        Pontuacao_dentes * 0.12 +
        Pontuacao_vazamentos * 0.10 +
        Pontuacao_carro * 0.15 +
        Pontuacao_luz * 0.10 +
        Pontuacao_iluminacao * 0.12 +
        Pontuacao_lixo * 0.12 +
        Pontuacao_oleo * 0.10 +
        Pontuacao_doar * 0.09 +
        Pontuacao_transporte * 0.10
    )

    return round(EcoScore, 2)



# ======== FUNÇÃO: DICAS ========
def dicas(EcoScore):
    print(f"\nSeu EcoScore é: {EcoScore}")

    if EcoScore >= 80:
        print("ÍDOLO VERDE: você é um ídolo para este planeta!")
        while True:
            escolha = input("\nGostaria de receber recomendações ecológicas? (1-Sim / 2-Não): ")
            if escolha == "1":
                print("\n* para continuar no topo: *")
                print("mantenha seus hábitos e compartilhe seus pensamentos.")
                print("continue sempre se informando sobre sustentabilidade.")
                print("mostre que dá para viver bem e cuidar do planeta ao mesmo tempo.")
                break
            elif escolha == "2":
                print("Fim do EcoScore. Muito obrigado!\n")
                break
            else:
                print("Erro: valor inválido. Tente novamente.")

    elif EcoScore >= 60:
        print("CAMINHO ATÉ A GLORIA: você já é um exemplo para muitos!")
        while True:
            escolha = input("\nGostaria de receber recomendações ecológicas? (1-Sim / 2-Não): ")
            if escolha == "1":
                print("\n* mas ainda é possível alcançar a gloria: *")
                print("apoie campanhas e projetos ambientais na sua cidade.")
                print("ajude familiares e amigos a adotarem hábitos mais sustentáveis.")
                print("busque comprar produtos biodegradáveis.")
                break
            elif escolha == "2":
                print("Fim do EcoScore. Muito obrigado!\n")
                break
            else:
                print("Erro: valor inválido. Tente novamente.")
    
    elif EcoScore >= 40:
        print("AJUDANTE EM ASCENSÃO: a evolução faz parte do processo!")
        while True:
            escolha = input("\nGostaria de receber recomendações ecológicas? (1-Sim / 2-Não): ")
            if escolha == "1":
                print("agora é questão de constância: ")
                print("peça e ofereça carona para seus amigos e familiares.")
                print("doe roupas e objetos que você não utiliza mais.")
                print("leve sua garrafa de água para evitar descartáveis.")
                print("utilize bicicletas ou patinetes elétricos para fazer trajetos curtos")
                break
            elif escolha == "2":
                print("Fim do EcoScore. Muito obrigado!\n")
                break
            else:
                print("Erro: valor inválido. Tente novamente.")    
            
    else:
        print("DESAFIANTE SUSTENTAVEL: um dia ou dia 1?")
        while True:
            escolha = input("\nGostaria de receber recomendações ecológicas? (1-Sim / 2-Não): ")
            if escolha == "1":
                print("comece simples, mas comece:")
                print("comece a separar o lixo reciclável do comum.")
                print("feche a torneira ao escovar os dentes e ao ensaboar as mãos.")
                print("desligue as luzes e aparelhos domésticos quando sair de casa.")
                print("evite jogar lixos nas ruas.")
                print("durante o dia, aproveite a luz natural ao invés de gastar energia.")
                break
            elif escolha == "2":
                print("Fim do EcoScore. Muito obrigado!\n")
                break
            else:
                print("Erro: valor inválido. Tente novamente.")


# ======== MENU PRINCIPAL ========
def main():
    while True:
        print("=========== MENU ECO-SCORE ===========")
        print("1 – Cadastrar novo usuário")
        print("2 – Fazer login")
        print("3 – Sair")
        print("======================================")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            email = login_usuario()
            if email:
                mostrar_historico(email)
                respostas = questionario()
                score = pontuacao(*respostas)
                dicas(score)
                salvar_resultado(email, score)
        elif opcao == "3":
            print("Encerrando o sistema EcoScore...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

if __name__ == "__main__":
    main()