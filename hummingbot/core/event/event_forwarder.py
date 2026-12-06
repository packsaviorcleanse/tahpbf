#!/usr/bin/env python
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh

from typing import Callable

from hummingbot.core.event.event_listener import EventListener
from hummingbot.core.pubsub import PubSub


class EventForwarder(EventListener):
    def __init__(self, to_function: Callable[[any], None]):
        super().__init__()
        self._to_function: Callable[[any], None] = to_function

    def __call__(self, arg: any):
        self._to_function(arg)


class SourceInfoEventForwarder(EventListener):
    def __init__(self, to_function: Callable[[int, PubSub, any], None]):
        super().__init__()
        self._to_function: Callable[[int, PubSub, any], None] = to_function

    def __call__(self, arg: any):
        self._to_function(self.current_event_tag, self.current_event_caller, arg)
