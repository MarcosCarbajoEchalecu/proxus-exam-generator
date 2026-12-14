"""Abre la demo de Streamlit y la despierta si está dormida."""
import sys

from playwright.sync_api import sync_playwright

URL = "https://proxus-marcos-demo.streamlit.app/"
BOTON = "Yes, get this app back up!"

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page()
    pagina.goto(URL, wait_until="domcontentloaded", timeout=60_000)
    pagina.wait_for_timeout(10_000)

    boton = pagina.get_by_role("button", name=BOTON)
    if boton.count():
        boton.click()
        print("La demo estaba dormida: pulsado el botón de despertar.")
        pagina.wait_for_timeout(90_000)
        if pagina.get_by_role("button", name=BOTON).count():
            print("La demo sigue dormida tras 90 s.")
            sys.exit(1)
    else:
        print("La demo ya estaba despierta.")

    navegador.close()
