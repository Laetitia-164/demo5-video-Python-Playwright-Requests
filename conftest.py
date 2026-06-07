import pytest
from playwright.sync_api import sync_playwright

#cycle de vie
# 1-démarrer Playwright
# 2-ouvrir Chromium
# 3-créer une page
# 4-donner la page au test
# 5-fermer tout proprement après

#Une fixture c'est une fonction qui prépare quelque chose avant le test et nettoie après.

@pytest.fixture
def page():
    with sync_playwright() as p:
        ## avant le test
        # Chrome ouvert
        browser = p.chromium.launch(headless=True)

        # fenêtre privée / profil utilisateur
        context = browser.new_context()

        # Page = onglet
        page = context.new_page()

        ## test
        yield page # donne la page au test

        ## après le test
        # fermeture automatique - BIEN FERMER LA SESSION
        context.close()
        browser.close()