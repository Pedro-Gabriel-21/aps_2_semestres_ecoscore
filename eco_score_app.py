import streamlit as st
import csv
import os
from datetime import datetime

ARQUIVO_USUARIOS = "usuarios.csv"
ARQUIVO_HISTORICO = "historico.csv"

# ======== FUNÇÕES DE ARQUIVOS ========
def carregar_usuarios():
    if not os.path.exists(ARQUIVO_USUARIOS):
        with open(ARQUIVO_USUARIOS, "w", newline="") as f:
            csv.writer(f).writerow(["nome", "email", "senha"])
    with open(ARQUIVO_USUARIOS, "r", newline="") as f:
        return list(csv.DictReader(f))

def salvar_usuario(nome, email, senha):
    with open(ARQUIVO_USUARIOS, "a", newline="") as f:
        csv.writer(f).writerow([nome, email, senha])

def salvar_resultado(email, score):
    with open(ARQUIVO_HISTORICO, "a", newline="") as f:
        writer = csv.writer(f)
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        writer.writerow([email, score, data_hora])

def ultimo_historico(email):
    if not os.path.exists(ARQUIVO_HISTORICO):
        return None
    with open(ARQUIVO_HISTORICO, "r", newline="") as f:
        leitor = csv.reader(f)
        ultimo = None
        for linha in leitor:
            if linha and linha[0] == email:
                ultimo = (linha[1], linha[2])
        return ultimo

# ======== FUNÇÃO: PONTUAÇÃO ========
def calcular_ecoscore(respostas):
    (dentes, transporte, lixo, iluminacao, oleo, vazamentos, carro, luz, doar) = respostas

    pontos = dict.fromkeys([
        "dentes","transporte","lixo","iluminacao","oleo",
        "vazamentos","carro","luz","doar"], 0)

    if dentes == "Sim": pontos["dentes"] = 100
    if vazamentos == "Sim": pontos["vazamentos"] = 100
    if carro == "Balde": pontos["carro"] = 100
    if luz == "Sim": pontos["luz"] = 100
    if doar == "Sim": pontos["doar"] = 100
    if lixo == "Sim": pontos["lixo"] = 100
    if oleo == "Sim": pontos["oleo"] = 100

    transp_map = {
        "Carro combustão": 0, "Carro elétrico": 50,
        "Transporte público": 70, "A pé": 100, "Bicicleta": 100
    }
    ilum_map = {
        "Incandescente": 0, "Fluorescente": 60,
        "LED": 100, "Mistura": 80, "Luz solar": 100
    }
    pontos["transporte"] = transp_map[transporte]
    pontos["iluminacao"] = ilum_map[iluminacao]

    score = (
        pontos["dentes"]*0.12 + pontos["vazamentos"]*0.10 +
        pontos["carro"]*0.15 + pontos["luz"]*0.10 +
        pontos["iluminacao"]*0.12 + pontos["lixo"]*0.12 +
        pontos["oleo"]*0.10 + pontos["doar"]*0.09 +
        pontos["transporte"]*0.10
    )
    return round(score, 2)

# ======== INTERFACE STREAMLIT ========
st.set_page_config(page_title="EcoScore", page_icon="🌱", layout="centered")
st.title("🌿 Sistema EcoScore")

# Estado da sessão
if "login" not in st.session_state:
    st.session_state.login = False
if "usuario" not in st.session_state:
    st.session_state.usuario = None

menu = st.sidebar.radio("Navegação", ["Início", "Cadastro", "Login", "Questionário", "Resultado"])

# ======== INÍCIO ========
if menu == "Início":
    st.write("""
    Bem-vindo ao **EcoScore**!  
    Avalie seus hábitos sustentáveis, receba dicas e acompanhe sua evolução.
    """)

# ======== CADASTRO ========
elif menu == "Cadastro":
    st.header("📝 Cadastrar novo usuário")
    nome = st.text_input("Nome completo")
    email = st.text_input("E-mail")
    senha = st.text_input("Senha", type="password")
    if st.button("Cadastrar"):
        usuarios = carregar_usuarios()
        if any(u["email"] == email for u in usuarios):
            st.error("❌ Este e-mail já está cadastrado.")
        elif not nome or not email or not senha:
            st.warning("Preencha todos os campos.")
        else:
            salvar_usuario(nome, email, senha)
            st.success("✅ Cadastro realizado com sucesso!")

# ======== LOGIN ========
elif menu == "Login":
    st.header("🔐 Login")
    email = st.text_input("E-mail")
    senha = st.text_input("Senha", type="password")
    if st.button("Entrar"):
        usuarios = carregar_usuarios()
        user = next((u for u in usuarios if u["email"] == email and u["senha"] == senha), None)
        if user:
            st.session_state.login = True
            st.session_state.usuario = user
            st.success(f"Bem-vindo(a), {user['nome']}!")
        else:
            st.error("E-mail ou senha incorretos.")
    if st.session_state.login:
        hist = ultimo_historico(st.session_state.usuario["email"])
        if hist:
            st.info(f"📊 Último EcoScore: {hist[0]} (em {hist[1]})")
        else:
            st.info("Nenhum histórico encontrado.")

# ======== QUESTIONÁRIO ========
elif menu == "Questionário":
    st.header("🌎 Questionário Ambiental")
    if not st.session_state.login:
        st.warning("Você precisa estar logado para responder.")
        st.stop()

    st.write("Responda sinceramente as perguntas abaixo:")
    vazamentos = st.radio("Você verifica vazamentos em casa com frequência?", ["Sim", "Não"])
    carro = st.radio("Você usa balde ou mangueira para lavar o carro?", ["Balde", "Mangueira"])
    dentes = st.radio("Você fecha a torneira ao escovar os dentes?", ["Sim", "Não"])
    transporte = st.selectbox("Qual meio de transporte você mais usa no dia?", 
                              ["Carro combustão","Carro elétrico","Transporte público","A pé","Bicicleta"])
    lixo = st.radio("Você separa o lixo reciclável do orgânico?", ["Sim", "Não"])
    doar = st.radio("Você costuma doar roupas, brinquedos e móveis ao invés de jogar fora?", ["Sim", "Não"])
    iluminacao = st.selectbox("Qual tipo de iluminação predomina na sua casa?",
                              ["Incandescente","Fluorescente","LED","Mistura","Luz solar"])
    luz = st.radio("Você aproveita a luz natural durante o dia?", ["Sim", "Não"])
    oleo = st.radio("Você separa o óleo de cozinha para descarte?", ["Sim", "Não"])

    if st.button("Calcular EcoScore"):
        respostas = (dentes, transporte, lixo, iluminacao, oleo, vazamentos, carro, luz, doar)
        score = calcular_ecoscore(respostas)
        st.session_state.ecoscore = score
        salvar_resultado(st.session_state.usuario["email"], score)
        st.success("Cálculo realizado! Vá para a aba **Resultado**.")

# ======== RESULTADO ========
elif menu == "Resultado":
    st.header("💚 Resultado do EcoScore")
    if "ecoscore" not in st.session_state:
        st.info("Você ainda não respondeu o questionário.")
        st.stop()
    score = st.session_state.ecoscore
    st.metric("Seu EcoScore", score)

    if score >= 80:
        st.success("🌳 ÍDOLO VERDE: você é um ídolo para este planeta!")
        dicas = [
            "Mantenha seus hábitos e compartilhe seus pensamentos.",
            "Continue se informando sobre sustentabilidade.",
            "Mostre que dá para viver bem e cuidar do planeta ao mesmo tempo."
        ]
    elif score >= 60:
        st.info("🌼 CAMINHO ATÉ A GLÓRIA: você já é um exemplo para muitos!")
        dicas = [
            "Apoie campanhas e projetos ambientais na sua cidade.",
            "Ajude familiares e amigos a adotarem hábitos mais sustentáveis.",
            "Busque comprar produtos biodegradáveis."
        ]
    elif score >= 40:
        st.warning("🌱 AJUDANTE EM ASCENSÃO: a evolução faz parte do processo!")
        dicas = [
            "Peça e ofereça carona para seus amigos e familiares.",
            "Doe roupas e objetos que você não utiliza mais.",
            "Leve sua garrafa de água para evitar descartáveis.",
            "Utilize bicicletas ou patinetes elétricos para fazer trajetos curtos."
        ]
    else:
        st.error("♻️ DESAFIANTE SUSTENTÁVEL: um dia ou dia 1?")
        dicas = [
            "Comece simples, mas comece:",
            "Comece a separar o lixo reciclável do comum.",
            "Feche a torneira ao escovar os dentes e ao ensaboar as mãos.",
            "Desligue as luzes e aparelhos domésticos quando sair de casa.",
            "Durante o dia, aproveite a luz natural ao invés de gastar energia."
        ]

    if st.button("Mostrar recomendações ecológicas"):
        st.subheader("🌿 Recomendações ecológicas:")
        for dica in dicas:
            st.write(f"- {dica}")
