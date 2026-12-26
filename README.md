# devan-bot-app
DEVAN BOT android app
main.py
python from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.05, 0.10, 1)

class DevanBot(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=18
        )

        layout.add_widget(Label(
            text="[b]DEVAN BOT[/b]",
            markup=True,
            font_size=34
        ))

        layout.add_widget(Label(
            text="Asisten pintar buatan Devan",
            font_size=17
        ))

        layout.add_widget(Button(
            text="MULAI CHAT",
            font_size=20
        ))

        layout.add_widget(Button(
            text="MINI GAMES",
            font_size=20
        ))

        return layout

DevanBot().run()
