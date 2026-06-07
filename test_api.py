import requests
# pour les valeurs à vérifier regarder la documentation apple définissant le standard HLS

def test_API():
    # variable
    #URL est un flux HLS de test public d'Akamai utilisé pour les essais de lecteurs vidéo et de streaming.
    URL = "https://cph-p2p-msl.akamaized.net/hls/live/2000341/test/master.m3u8"

    # requête get pour récupérer la réponse dans un objet r.
    r = requests.get(URL)

    ## 1 - je vérifie la réponse
    assert r.status_code == 200, "Le serveur ne répond pas 200 ie Requête traitée avec succès"

    ## 2 - je vérifie le contenu du header
    #Le Content-Type indique au client quel type de contenu le serveur renvoie.
    content_type = r.headers.get('Content-Type')
    # — c'est le Content-Type que le serveur doit renvoyer pour du HLS.
    # La valeur complète est application/vnd.apple.mpegurl.
    # Si le serveur renvoie autre chose (ex: text/html), ça veut dire qu'il a renvoyé une erreur ou une mauvaise ressource.
    assert "mpegurl" in content_type.lower()

    ## 3 - je vérifie le contenu du body
    body = r.text
    # c'est la signature d'un fichier HLS. Tout manifest .m3u8 valide commence par cette ligne.
    # Si elle est absente, le fichier est corrompu ou ce n'est pas un vrai stream HLS.
    assert "#EXTM3U" in body
