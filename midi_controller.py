import ctypes
from ctypes import wintypes
from event_dispatcher import EventDispatcher


DWORD_PTR = ctypes.c_size_t
CALLBACK_FUNCTION = 0x00030000

winmm = ctypes.WinDLL("winmm")


class MIDIController:
    def __init__(self, device_id=0):
        self.events = EventDispatcher()
        
        self.pressed = {}
        self.unpressed = {}
        self.knob_changes = {}

        self.handle = wintypes.HANDLE()

        self.CALLBACK = ctypes.WINFUNCTYPE(
            None,
            wintypes.HANDLE,
            wintypes.UINT,
            DWORD_PTR,
            DWORD_PTR,
            wintypes.DWORD,
        )

        # Keep a reference to the callback so Python
        # doesn't garbage collect it.
        self.callback = self.CALLBACK(self._midi_callback)

        result = winmm.midiInOpen(
            ctypes.byref(self.handle),
            device_id,
            ctypes.cast(self.callback, ctypes.c_void_p),
            0,
            CALLBACK_FUNCTION,
        )

        if result != 0:
            raise RuntimeError(f"midiInOpen failed: {result}")

        result = winmm.midiInStart(self.handle)

        if result != 0:
            winmm.midiInClose(self.handle)
            raise RuntimeError(f"midiInStart failed: {result}")

    def _midi_callback(self, handle, message, instance, param1, param2):
        status = param1 & 0xFF
        data1 = (param1 >> 8) & 0xFF
        data2 = (param1 >> 16) & 0xFF

        message_type = status & 0xF0
        channel = status & 0x0F
        
        print(f"{status=}, {channel=}")

        if message_type == 0x90:
            key_type = "key" if channel == 0 else "pad"
            self.events.emit(f"{key_type}_pressed", data1, data2)
            self.events.emit(f"{key_type}_pressed", data1, data2)

        elif message_type == 0x80:
            key_type = "key" if channel == 0 else "pad"
            self.events.emit(f"{key_type}_released", data1, data2)

        elif message_type == 0xB0:
            self.events.emit("control_changed", data1, data2)

    def stop(self):
        if self.handle:
            winmm.midiInStop(self.handle)
            winmm.midiInReset(self.handle)
            winmm.midiInClose(self.handle)
            self.handle = None