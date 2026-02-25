from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

# ==============================
# CONFIG
# ==============================

load_dotenv()

USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")

URL_LOGIN = "https://cds.digisac.app/login"


# ==============================
# LOGIN
# ==============================

def fazer_login(page):
    print("Abrindo página de login...")
    page.goto(URL_LOGIN)

    page.wait_for_selector("#username", timeout=15000)
    page.wait_for_selector("#password", timeout=15000)

    print("Preenchendo credenciais...")
    page.fill("#username", USUARIO)
    page.fill("#password", SENHA)

    print("Clicando em entrar...")
    page.locator('button[type="submit"]').click()

    # esperar redirecionar para home
    page.wait_for_url("https://cds.digisac.app/")
    page.wait_for_timeout(5000)

    print("Login finalizado!")


# ==============================
# ABRIR ESTATÍSTICAS
# ==============================

def abrir_estatisticas(page):
    print("Esperando menu aparecer...")
    page.wait_for_selector(".arrow-down", timeout=20000)

    print("Expandindo submenu...")
    page.locator(".arrow-down").first.click()

    print("Esperando opção estatísticas...")
    botao = page.get_by_test_id("menu-button-statistics_service_statistics")
    botao.wait_for(timeout=20000)

    print("Abrindo Estatísticas de atendimentos...")
    botao.click()

    page.wait_for_load_state("networkidle")
    print("Página de estatísticas aberta!")


# ==============================
# EXECUÇÃO PRINCIPAL
# ==============================

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=False)
    pagina = navegador.new_page()

    fazer_login(pagina)
    abrir_estatisticas(pagina)

    input("Pressione ENTER para fechar...")
    navegador.close()