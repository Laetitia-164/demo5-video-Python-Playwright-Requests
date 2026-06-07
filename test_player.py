import time

from pages.hls_page import hls_page
from playwright.sync_api import Playwright, sync_playwright, expect


def test_boutonPlay(page):

    # URL
    page.goto("https://hlsjs.video-dev.org/demo/")
    expect(page).to_have_title("hls.js demo")

    # instancier : créer un objet concret à partir d’une classe
    hlsPage = hls_page(page)

    #bouton play
    hlsPage.click_play()

    # exécution de code js - attends jusqu’à ce que la vidéo soit en lecture
    page.wait_for_function("document.getElementById('video').paused === false")

    # vérifier
    # 1 / bouton change état play paused -- non ici à cause du type bouton
    # 2 / Le player passe en “playing" -- oui
    # 3 / temps vidéo avance -- oui

    ## 2 JavaScript exécuté dans le navigateur par Playwright.
    # page.evaluate() dit à Playwright : "exécute ce bout de JS dans la page ouverte et renvoie-moi le résultat".
    # document.getElementById('video').paused
    # .paused c'est une propriété native de tout élément <video> en JavaScript. Elle vaut True si la vidéo est en pause, False si elle joue.

    is_paused = page.evaluate("document.getElementById('video').paused")
    assert is_paused == False

    ## 3 / temps
    page.wait_for_function("document.getElementById('video').currentTime > 0")
    current_time = page.evaluate("document.getElementById('video').currentTime")
    # wait for function retourne obj js - page.evaluate("") pour python

    assert current_time > 0

    time.sleep(3)
    current_time2 = page.evaluate("document.getElementById('video').currentTime")

    # la vidéo ne démarre pas forcément à 0s.
    assert current_time2 > current_time