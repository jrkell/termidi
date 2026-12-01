from collections import defaultdict
from typing import Callable


class EventDispatcher:
    def __init__(self):
        self.listeners: dict[str, list[Callable]] = defaultdict(list)

    def subscribe(self, event: str, callback: Callable):
        """Register a function to receive an event."""
        self.listeners[event].append(callback)

    def unsubscribe(self, event: str, callback: Callable):
        """Remove a function from an event."""
        if callback in self.listeners[event]:
            self.listeners[event].remove(callback)

    def emit(self, event: str, *args, **kwargs):
        """Notify all functions subscribed to an event."""
        for callback in self.listeners[event].copy():
            callback(*args, **kwargs)