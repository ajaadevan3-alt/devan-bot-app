from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.05, 0.10, 1)

class DevanBotLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 10
        self.add_widget(Label(text='DEVAN BOT', font_size=32, bold=True, size_hint_y=0.2))
        self.add_widget(Label(text='Halo! Saya Devan Bot, siap membantu.', font_size=16))
        self.input_text = TextInput(hint_text='Ketik pesan disini...', size_hint_y=0.2, multiline=False)
        self.add_widget(self.input_text)
        self.label_jawaban = Label(text='Bot: ...', font_size=16)
        self.add_widget(self.label_jawaban)
        btn = Button(text='KIRIM', size_hint_y=0.2, background_color=(0.2, 0.6, 1, 1))
        btn.bind(on_press=self.kirim_pesan)
        self.add_widget(btn)

    def kirim_pesan(self, instance):
        pesan = self.input_text.text.strip()
        if pesan:
            self.label_jawaban.text = f'Bot: Kamu bilang "{pesan}"'
            self.input_text.text = ''
        else:
            self.label_jawaban.text = 'Bot: Ketik dulu dong...'

class DevanBotApp(App):
    def build(self):
        return DevanBotLayout()

if __name__ == '__main__':
    DevanBotApp().run()
