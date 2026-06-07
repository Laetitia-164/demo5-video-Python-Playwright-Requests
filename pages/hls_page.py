# utiliser la commande py -m playwright codegen https://hlsjs.video-dev.org/demo/

class hls_page:

    #stocker l'état
    def __init__(self, page):
        self.page = page

    #action
    #En POM, le Page Object ne gère pas l'URL. C'est le test ou la fixture qui ouvre la page

    # def open(self):
    #     self.page.goto(self.url)
    #
    # def close(self):
    #     self.page.close()


    #<video id="video" controls="" autoplay="" playsinline="" class="videoCentered" style="width: 80%" src="blob:https://hlsjs.video-dev.org/54fdcfdf-1adf-490e-8943-05b5aefdf7a2"></video>
    #Le bouton Play n'est pas un élément HTML séparé
    # c'est le contrôle natif du navigateur intégré dans la balise <video>.
    #Ça veut dire que page.locator("#video").click() va cliquer au centre de la vidéo,
    # ce qui déclenche effectivement Play/Pause sur un player natif.

    def click_play(self):
        self.page.locator("#video").click()

#    page.locator("div").filter(has_text="Test your HLS streams in all").click()


