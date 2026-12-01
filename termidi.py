from textual.app import App
from textual.containers import (
    Container,
    HorizontalGroup,
    Vertical,
    VerticalGroup,
    Horizontal,
)
from textual.screen import ModalScreen
from textual.widgets import (
    Digits,
    Footer,
    Header,
    Input,
    Label,
    ListView,
    ListItem,
    RichLog,
    Static,
    TextArea,
)

from midi_controller import MIDIController


def get_black_key_label(note: str):
    return f"""
┬──┬
│  │
│  │
│  │
│  │
│{note}│
╰──╯
""".strip("\n")


def get_white_key_label(note: str):
    return f"""
│    │
│    │
│    │
│ {note}  │
╰────╯
""".strip("\n")


def get_divider_left_label():
    return """
┬───
│   
│   
│   
│   
│   
│   
""".strip("\n")


def get_divider_left_curved_label():
    return """
╭───
│   
│   
│   
│   
│   
│   
""".strip("\n")


def get_divider_middle_label():
    return """
──
  
  
  
  
  
  
""".strip("\n")


def get_divider_right_label():
    return """
───┬
   │
   │
   │
   │
   │
   │
""".strip("\n")


def get_divider_full_label():
    return """
┬────╮
│    │
│    │
│    │
│    │
│    │
│    │
""".strip("\n")


def get_controller(value: int = 0):
    value_str = f"{value:03d}"
    return f"""
╭───╮
│   │
│   │
│{value_str}│
│   │
│   │
╰───╯
""".strip("\n")


def get_pad():
    return """
┌────╖
│    ║
╘════╝
""".strip("\n")


def get_knob(value: int):
    value_str = f"{value:03d}"
    return f"""
╭───╮
│{value_str}│
╰───╯
""".strip("\n")


class Key(Label):
    def __init__(self, label_text, key_num, colour):
        self.key_num = key_num
        super().__init__(label_text, classes=colour, id=f"key-{key_num}")


class TerMIDI(App):
    BINDINGS = [("q", "quit", "quit"), ("l", "toggle_log", "toggle log")]

    CSS = """
        .main-layout {
            height: 1fr;
            padding: 1 2;
        }

        Label {
            width: auto;
            height: auto;
        }

        #top-controllers {
            height: auto;
            width: 1fr;
            margin-bottom: 2;
        }

        .controller-panel {
            height: auto;
            padding: 0 1;
        }

        #pitch-panel {
            width: 20%;
        }

        #pads-panel {
            width: 40%;
        }

        #knobs-panel {
            width: 40%;
        }

        .control-row {
            height: auto;
            width: auto;
        }

        .control-group {
            height: auto;
            width: auto;
            padding: 0 1;
            align: center middle;
        }

        #top-keys {
            height: auto;
            width: auto;
            align: center middle;
        }

        #bottom-keys {
            height: auto;
            width: auto;
            align: center middle;
        }

        Label.white {
            background: $surface-lighten-3;
            color: $text;
            text-style: bold;
        }

        Label.black {
            background: $surface-darken-3;
            color: $text;
        }

        Label.pressed {
            background: $primary-muted;
            color: $text-primary;
            text-style: bold;
        }

        .section-heading {
            color: $text-muted;
            text-style: bold;
            margin-top: 1;
            margin-bottom: 0;
            padding-left: 1;
        }

        #log-section {
            dock: bottom;
            height: 20;
            width: 1fr;
        }

        #rich-log {
            height: 1fr;
            margin-top: 1;
            padding: 1;
            border: round $secondary;
            background: $surface;
            color: $text;
        }
    """

    def compose(self):
        yield Header(show_clock=True, icon="🎹")

        with Vertical(classes="main-layout"):

            with HorizontalGroup(id="top-controllers"):

                with VerticalGroup(classes="controller-panel", id="pitch-panel"):
                    yield Label("PITCH CONTROLS", classes="section-heading")

                    with HorizontalGroup():
                        yield Label(get_controller())
                        yield Label(get_controller())

                with VerticalGroup(classes="controller-panel", id="pads-panel"):
                    yield Label("PADS", classes="section-heading")

                    with HorizontalGroup(classes="control-row"):
                        with VerticalGroup(classes="control-group"):
                            yield Label(get_pad(), id="pad-40")
                            yield Label(get_pad(), id="pad-36")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_pad(), id="pad-41")
                            yield Label(get_pad(), id="pad-37")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_pad(), id="pad-42")
                            yield Label(get_pad(), id="pad-38")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_pad(), id="pad-43")
                            yield Label(get_pad(), id="pad-39")

                with VerticalGroup(classes="controller-panel", id="knobs-panel"):
                    yield Label("KNOBS", classes="section-heading")

                    with HorizontalGroup(classes="control-row"):
                        with VerticalGroup(classes="control-group"):
                            yield Label(get_knob(0), id="controller-24")
                            yield Label(get_knob(0), id="controller-28")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_knob(0), id="controller-25")
                            yield Label(get_knob(0), id="controller-29")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_knob(0), id="controller-26")
                            yield Label(get_knob(0), id="controller-30")

                        with VerticalGroup(classes="control-group"):
                            yield Label(get_knob(0), id="controller-27")
                            yield Label(get_knob(0), id="controller-31")

            yield Label("PADS", classes="section-heading")

            with HorizontalGroup(id="top-keys"):
                yield Key(get_divider_left_curved_label(), 48, "white")
                yield Key(get_black_key_label("D♭"), 49, "black")
                yield Key(get_divider_middle_label(), 50, "white")
                yield Key(get_black_key_label("E♭"), 51, "black")
                yield Key(get_divider_right_label(), 52, "white")

                yield Key(get_divider_left_label(), 53, "white")
                yield Key(get_black_key_label("G♭"), 54, "black")
                yield Key(get_divider_middle_label(), 55, "white")
                yield Key(get_black_key_label("A♭"), 56, "black")
                yield Key(get_divider_middle_label(), 57, "white")
                yield Key(get_black_key_label("B♭"), 58, "black")
                yield Key(get_divider_right_label(), 59, "white")

                yield Key(get_divider_left_label(), 60, "white")
                yield Key(get_black_key_label("D♭"), 61, "black")
                yield Key(get_divider_middle_label(), 62, "white")
                yield Key(get_black_key_label("E♭"), 63, "black")
                yield Key(get_divider_right_label(), 64, "white")

                yield Key(get_divider_left_label(), 65, "white")
                yield Key(get_black_key_label("G♭"), 66, "black")
                yield Key(get_divider_middle_label(), 67, "white")
                yield Key(get_black_key_label("A♭"), 68, "black")
                yield Key(get_divider_middle_label(), 69, "white")
                yield Key(get_black_key_label("B♭"), 70, "black")
                yield Key(get_divider_right_label(), 71, "white")
                yield Key(get_divider_full_label(), 72, "white")

            with HorizontalGroup(id="bottom-keys"):
                yield Key(get_white_key_label("C"), 48, "white")
                yield Key(get_white_key_label("D"), 50, "white")
                yield Key(get_white_key_label("E"), 52, "white")
                yield Key(get_white_key_label("F"), 53, "white")
                yield Key(get_white_key_label("G"), 55, "white")
                yield Key(get_white_key_label("A"), 57, "white")
                yield Key(get_white_key_label("B"), 59, "white")
                yield Key(get_white_key_label("C"), 60, "white")
                yield Key(get_white_key_label("D"), 62, "white")
                yield Key(get_white_key_label("E"), 64, "white")
                yield Key(get_white_key_label("F"), 65, "white")
                yield Key(get_white_key_label("G"), 67, "white")
                yield Key(get_white_key_label("A"), 69, "white")
                yield Key(get_white_key_label("B"), 71, "white")
                yield Key(get_white_key_label("C"), 72, "white")

            with VerticalGroup(id="log-section", disabled=True):
                yield Label("MIDI EVENTS", classes="section-heading")
                yield RichLog(id="rich-log")

        yield Footer()

    def on_mount(self):
        self.midi = MIDIController()

        self.midi.events.subscribe("key_pressed", self.handle_key_pressed)

        self.midi.events.subscribe("key_released", self.handle_key_released)

        self.midi.events.subscribe("pad_pressed", self.handle_pad_pressed)

        self.midi.events.subscribe("pad_released", self.handle_pad_released)

        self.midi.events.subscribe("control_changed", self.handle_control_changed)

    def action_toggle_log(self):
        rich_log = self.query_one("#log-section", VerticalGroup)
        rich_log.visible = not rich_log.visible

    def log_message(self, message):
        rich_log = self.query_one("#rich-log", RichLog)
        rich_log.write(message)

    def handle_key_pressed(self, key_num, velocity):
        self.log_message(f"Key {key_num} pressed with velocity {velocity}")
        top_row = self.query_one("#top-keys", HorizontalGroup)
        bottom_row = self.query_one("#bottom-keys", HorizontalGroup)

        try:
            top_row_match = top_row.query_one(f"#key-{key_num}", Label)
            top_row_match.add_class("pressed")
        except:
            pass

        try:
            bottom_row_match = bottom_row.query_one(f"#key-{key_num}", Label)
            bottom_row_match.add_class("pressed")
        except:
            pass

    def handle_key_released(self, key_num, velocity):
        self.log_message(f"Key {key_num} released")
        top_row = self.query_one("#top-keys", HorizontalGroup)
        bottom_row = self.query_one("#bottom-keys", HorizontalGroup)

        try:
            top_row_match = top_row.query_one(f"#key-{key_num}", Label)
            top_row_match.remove_class("pressed")
        except:
            pass

        try:
            bottom_row_match = bottom_row.query_one(f"#key-{key_num}", Label)
            bottom_row_match.remove_class("pressed")
        except:
            pass

    def handle_pad_pressed(self, pad_num, velocity):
        self.log_message(f"Pad {pad_num} pressed with velocity {velocity}")

        pad = self.query_one(f"#pad-{pad_num}", Label)
        pad.add_class("pressed")

    def handle_pad_released(self, pad_num, velocity):
        self.log_message(f"Pad {pad_num} released")

        pad = self.query_one(f"#pad-{pad_num}", Label)
        pad.remove_class("pressed")

    def handle_control_changed(self, controller, value):
        self.log_message(f"Controller {controller} changed to {value}")

        controller = self.query_one(f"#controller-{controller}", Label)
        controller.update(get_knob(value))


if __name__ == "__main__":
    app = TerMIDI()
    app.run()
