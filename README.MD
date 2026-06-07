# HLS Test Automation — Projet Portfolio

Projet de tests automatisés sur un stream HLS public, réalisé avec Python, Pytest, Playwright et requests.

## Stack technique

- Python 3.x
- Pytest
- Playwright (Python)
- requests

## Structure du projet

```
projet_hls/
├── conftest.py          # Fixtures Pytest (cycle de vie du navigateur)
├── pages/
│   └── hls_page.py      # Page Object Model — site hls.js demo
├── test_api.py          # Tests API — validation du stream HLS via requests
└── test_player.py       # Tests UI — validation du player via Playwright
```

## Installation

```bash
pip install pytest requests playwright pytest-playwright
playwright install chromium
```

## Lancer les tests

```bash
# Tous les tests
pytest -v

# Tests API uniquement
pytest test_api.py -v

# Tests Player uniquement
pytest test_player.py -v
```

## Ce que les tests vérifient

### test_api.py
- Le serveur répond `200 OK`
- Le `Content-Type` contient `mpegurl` (format HLS)
- Le body du manifest commence par `#EXTM3U`

### test_player.py
- Le titre de la page est correct
- Le bouton Play est cliquable
- La vidéo passe en état "playing" (non pausée)
- Le `currentTime` avance après lecture

## Site et stream testés

- Player : [hls.js demo](https://hlsjs.video-dev.org/demo/)
- Stream : `https://cph-p2p-msl.akamaized.net/hls/live/2000341/test/master.m3u8`