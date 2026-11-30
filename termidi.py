from textual.app import App
from textual.containers import Container, HorizontalGroup, Vertical, Horizontal
from textual.screen import ModalScreen
from textual.widgets import Footer, Header, Input, Label, ListView, ListItem, Static, TextArea

def get_black_key_label(note: str, id: str):
    return Label(f"""
|  |
|  |
|  |
|  |
|{note}|
|__|
""".strip("\n"), id=f"black-{id}", classes="black")

def get_white_key_label(note: str):
    return Label(f"""
|    |
|    |
|    |
| {note}  |
|____|
""".strip("\n"), classes="white")

def get_divider_left_label():
    return Label("""
|   
|   
|   
|   
|   
|   
""".strip("\n"), classes="white")
    
def get_divider_middle_label():
    return Label("""
  
  
  
  
  
  
""".strip("\n"), classes="white")
    
def get_divider_right_label():
    return Label("""
   |
   |
   |
   |
   |
   |
""".strip("\n"), classes="white")
    
def get_divider_full_label():
    return Label("""
|    |
|    |
|    |
|    |
|    |
|    |
""".strip("\n"), classes="white")    

class MidiApp(App):
    BINDINGS = [
            ("q", "quit", "quit"),
        ]
    
    CSS = """
    Label {
        height: auto
    }
    Label.white {
        background: white;
        color: black;
    }
    Label.black {
        background: black;
        color: white;
    }
    """
    
    def compose(self):
        yield Header(show_clock=True, icon='🎹')
        with Vertical():
            with HorizontalGroup(id="keyboard", classes="white"):
                yield get_divider_left_label()
                yield get_black_key_label("D♭", "1")
                yield get_divider_middle_label()
                yield get_black_key_label("E♭", "2")
                yield get_divider_right_label()
                
                yield get_divider_left_label()
                yield get_black_key_label("G♭", "3")
                yield get_divider_middle_label()
                yield get_black_key_label("A♭", "4")
                yield get_divider_middle_label()
                yield get_black_key_label("B♭", "5")
                yield get_divider_right_label()
                
                yield get_divider_left_label()
                yield get_black_key_label("D♭", "6")
                yield get_divider_middle_label()
                yield get_black_key_label("E♭", "7")
                yield get_divider_right_label()
                
                yield get_divider_left_label()
                yield get_black_key_label("G♭", "8")
                yield get_divider_middle_label()
                yield get_black_key_label("A♭", "9")
                yield get_divider_middle_label()
                yield get_black_key_label("B♭", "10")
                yield get_divider_right_label()
                yield get_divider_full_label()
            with HorizontalGroup(classes="white"):
                yield get_white_key_label("C")
                yield get_white_key_label("D")
                yield get_white_key_label("E")
                yield get_white_key_label("F")
                yield get_white_key_label("G")
                yield get_white_key_label("A")
                yield get_white_key_label("B")
                yield get_white_key_label("C")
                yield get_white_key_label("D")
                yield get_white_key_label("E")
                yield get_white_key_label("F")
                yield get_white_key_label("G")
                yield get_white_key_label("A")
                yield get_white_key_label("B")
                yield get_white_key_label("C")

    def on_mount(self):
        label = self.query_one("#black-10", Label)
        label.add_class("pressed")
        # keyboard_label.update(f"{DIVIDER_LEFT}{BLACK_KEY_OFF}{DIVIDER_MIDDLE}{BLACK_KEY_ON}{DIVIDER_RIGHT}")
        
if __name__ == "__main__":
    app = MidiApp()
    app.run()
