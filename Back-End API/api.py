from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

load_dotenv()

USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")

URL_LOGIN = "https://cds.digisac.app/login"


def fazer_login(page):
    print("Abrindo página de login...")
    page.goto(URL_LOGIN)

    page.fill("#username", USUARIO)
    page.fill("#password", SENHA)

    page.locator('button[type="submit"]').click()

    # esperar redirecionar para home
    page.wait_for_url("https://cds.digisac.app/")

    # esperar menu lateral carregar
    page.wait_for_timeout(5000)

    print("Login finalizado!")


def abrir_estatisticas(page):
    print("Abrindo menu de estatísticas...")

    page.wait_for_selector('[data-testid="menu-button-statistics_service_statistics"]', timeout=15000)
    page.click('[data-testid="menu-button-statistics_service_statistics"]')

    page.wait_for_load_state("networkidle")

    print("Página de estatísticas aberta!")

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=False)
    pagina = navegador.new_page()

    fazer_login(pagina)
    abrir_estatisticas(pagina)

    input("Pressione ENTER para fechar...")
    navegador.close()