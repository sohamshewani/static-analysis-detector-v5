from typing import Set, Any


class Reporter:
    def __init__(self, dead_code: Set[str], memory_leaks: Set[str]) -> None:
        self.dead_code = dead_code
        self.memory_leaks = memory_leaks

    def generate_report(self) -> str:
        report = 'Dead Code:
-----------------

' + '
'.join(self.dead_code) + '

Memory Leaks:
-----------------

' + '
'.join(self.memory_leaks)
        return report