from kivy.config import Config
Config.set('graphics', 'fullscreen', '0')
Config.set('graphics', 'width', '600')
Config.set('graphics', 'height', '500')

from kivy.lang import Builder
Builder.load_string("""
<TextWidget>:
    CustomSpinner:
        test: 'Home'
        values: '1回', '2回', '3回' , '4回', '5回', '6回', '7回', '8回', '8回', '10回', '11回', '12回', '13回', '14回'
        size_hint: None, None
        size: 100, 44
        pos_hint: {'center_x': .5, 'center_y': .5}
        on_text: root.on_spinner_change(self.text)

    Button:
        id: button11
        size: 70, 100
        pos: 25, 400
        text: 'O K'
        on_press: root.on_command(kwargs="11")

    Button:
        id: button12
        size: 70, 100
        pos: 25, 300
        text: 'O K'
        on_press: root.on_command(kwargs="12")

    Button:
        id: button21
        size: 70, 100
        pos: 100, 400
        text: 'O K'
        on_press: root.on_command(kwargs="21")

    Button:
        id: button22
        size: 70, 100
        pos: 100, 300
        text: 'O K'
        on_press: root.on_command(kwargs="22")

    Button:
        id: button23
        size: 70, 100
        pos: 100, 200
        text: 'O K'
        on_press: root.on_command(kwargs="23")

    Button:
        id: button24
        size: 70, 100
        pos: 100, 100
        text: 'O K'
        on_press: root.on_command(kwargs="24")

    Button:
        id: button31
        size: 70, 100
        pos: 175, 400
        text: 'O K'
        on_press: root.on_command(kwargs="31")

    Button:
        id: button33
        size: 70, 100
        pos: 175, 200
        text: 'O K'
        on_press: root.on_command(kwargs="33")

    Button:
        id: button34
        size: 70, 100
        pos: 175, 100
        text: 'O K'
        on_press: root.on_command(kwargs="34")

    Button:
        id: button44
        size: 70, 100
        pos: 250, 100
        text: 'O K'
        on_press: root.on_command(kwargs="44")

    Button:
        id: button52
        size: 70, 100
        pos: 325, 300
        text: 'O K'
        on_press: root.on_command(kwargs="52")

    Button:
        id: button54
        size: 70, 100
        pos: 325, 100
        text: 'O K'
        on_press: root.on_command(kwargs="54")

    Button:
        id: button61
        size: 70, 100
        pos: 400, 400
        text: 'O K'
        on_press: root.on_command(kwargs="61")
""")


from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.spinner import Spinner
from memoapp import memoapp
import japanize_kivy

class kaisuu:
    i = ""

class TextWidget(Widget):
    def on_spinner_change(self, text):
        kaisuu.i = text

    def on_command(self, **kwargs):
        button_num = int(kwargs["kwargs"])
        memoapp(button_num, kaisuu.i)
    
class CustomSpinner(Spinner):
    pass

class TestApp(App):
        def __init__(self, **kwargs):
            super(TestApp, self).__init__(**kwargs)
            self.title = 'MeMo'
        def build(self):
            return TextWidget()

if __name__ == '__main__':
    TestApp().run()
