from re import Pattern
from typing import Iterable, Literal, TypeAlias

# ################################ TYPING ######################################

_HashType: TypeAlias = Literal["hex", "base64"]

# ################################ HASHING #####################################

class HashHandler:
    end_output_marker: str
    re_end_output_with_hash: Pattern[str]
    end_format: str
    def __init__(self, end_output_marker: str) -> None: ...
    def _setup_patterns(self) -> None: ...
    def compute_hash(self, content: str) -> str: ...
    def compute_lines_hash(self, lines: Iterable[str]) -> str: ...
    def hex_to_base64_hash(self, hex_hash: str) -> str: ...
    def extract_hash_from_line(
        self,
        line: str,
    ) -> tuple[_HashType, str] | tuple[None, None]: ...
    def validate_hash(self, line: str, expected_hash: str) -> bool: ...
    def format_end_line_with_hash(
        self,
        line: str,
        new_hash: str,
        add_hash: bool = True,
        preserve_format: bool = False,
    ) -> str: ...
