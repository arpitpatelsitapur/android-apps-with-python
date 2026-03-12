import pygame
import random
from kivy.app import App
from kivy.uix.button import Button

# initialize sound
pygame.mixer.init()
sound = pygame.mixer.Sound("fahh.mp3")

class TapApp(App):

    def build(self):

        self.button = Button(
            text="TAP ANYWHERE",
            font_size=60,
            background_normal=""
        )

        self.button.bind(on_press=self.tap_action)

        return self.button

    def tap_action(self, instance):

        sound.play()

        # generate darker random colors (avoid white)
        instance.background_color = (
            random.uniform(0, 0.8),
            random.uniform(0, 0.8),
            random.uniform(0, 0.8),
            1
        )

        # vibration
        try:
            from plyer import vibrator
            vibrator.vibrate(0.1)
        except:
            pass


TapApp().run()
