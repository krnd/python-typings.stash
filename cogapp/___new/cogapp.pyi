import types
from re import Pattern
from typing import (
    IO,
    Any,
    ClassVar,
    Final,
    Iterable,
    Iterator,
    NoReturn,
    Self,
    Sequence,
    TextIO,
    TypeAlias,
)

from _typeshed import StrPath

from .hashhandler import HashHandler
from .utils import Redirectable

# ################################ TYPING ######################################

# A 4-item tuple as returned by `traceback.extract_tb`.
_FrameSummary: TypeAlias = tuple[str, int, str, str | None]

# ################################ GLOBALS #####################################

__version__: Final[str]

usage: Final[str]

# ################################ EXCEPTIONS ##################################

class CogError(Exception):
    def __init__(self, msg: str, file: str = "", line: int = 0) -> None: ...

class CogUsageError(CogError): ...
class CogInternalError(CogError): ...
class CogGeneratedError(CogError): ...
class CogUserException(CogError): ...
class CogCheckFailed(CogError): ...

# ################################ GENERATOR ###################################

class CogGenerator(Redirectable):
    markers: list[str]
    lines: list[str]
    options: CogOptions
    outstring: str
    def __init__(self, options: CogOptions | None = None) -> None: ...
    def parse_marker(self, line: str) -> None: ...
    def parse_line(self, line: str) -> None: ...
    def get_code(self) -> str: ...
    def evaluate(
        self,
        cog: Cog,
        globals: dict[str, Any],
        fname: str,
    ) -> str: ...
    # The `cog.msg` function.
    def msg(self, s: str) -> None: ...
    # The `cog.out` function.
    def out(
        self,
        sOut: str = "",
        dedent: bool = False,
        trimblanklines: bool = False,
    ) -> None: ...
    # The `cog.outl` function.
    def outl(
        self,
        sOut: str = "",
        *,
        dedent: bool = False,
        trimblanklines: bool = False,
    ) -> None: ...
    # The `cog.error` function.
    def error(self, msg: str = ...) -> NoReturn: ...

# ################################ OPTIONS #####################################

class CogOptions:
    args: list[str]
    include_path: list[str]
    defines: dict[str, str]
    show_version: bool
    make_writable_cmd: str | None
    replace: bool
    no_generate: bool
    output_name: str | None
    warn_empty: bool
    hash_output: bool
    delete_code: bool
    eof_can_be_end: bool
    suffix: str | None
    newlines: bool
    begin_spec: str
    end_spec: str
    end_output: str
    encoding: str
    verbosity: int
    prologue: str
    print_output: bool
    check: bool
    check_fail_msg: str | None
    diff: bool
    def __init__(self) -> None: ...
    def __eq__(self, other: object) -> bool: ...
    def clone(self) -> Self: ...
    def add_to_include_path(self, dirs: str) -> None: ...
    def parse_args(self, argv: Sequence[str]) -> None: ...
    def _parse_markers(self, val: str) -> None: ...
    def validate(self) -> None: ...

# ################################ ENGINE ######################################

class _CogModule(types.SimpleNamespace):
    # The dynamic `cog` module, as seen by generator code doing `import cog`.
    path: list[str]
    inFile: str
    outFile: str
    firstLineNum: int
    previous: str
    def msg(self, s: str) -> None: ...
    def out(
        self,
        sOut: str = "",
        dedent: bool = False,
        trimblanklines: bool = False,
    ) -> None: ...
    def outl(
        self,
        sOut: str = "",
        *,
        dedent: bool = False,
        trimblanklines: bool = False,
    ) -> None: ...
    def error(self, msg: str = ...) -> NoReturn: ...

class Cog(Redirectable):
    options: CogOptions
    cogmodulename: str
    cogmodule: _CogModule
    check_failed: bool
    hash_handler: HashHandler
    saved_include: list[str]
    saved_sys_path: list[str]
    # A regex for non-empty lines, used by `suffix_lines`.
    re_non_empty_lines: ClassVar[Pattern[str]]
    def __init__(self) -> None: ...
    def _fix_end_output_patterns(self) -> None: ...
    def show_warning(self, msg: str) -> None: ...
    def is_begin_spec_line(self, s: str) -> bool: ...
    def is_end_spec_line(self, s: str) -> bool: ...
    def is_end_output_line(self, s: str) -> bool: ...
    def create_cog_module(self) -> None: ...
    def open_output_file(self, fname: StrPath) -> TextIO: ...
    def open_input_file(self, fname: str) -> TextIO: ...
    def process_file(
        self,
        file_in: str | IO[str],
        file_out: str | IO[str],
        fname: str | None = None,
        globals: dict[str, Any] | None = None,
    ) -> None: ...
    def suffix_lines(self, text: str) -> str: ...
    def process_string(self, input: str, fname: str | None = None) -> str: ...
    def replace_file(self, old_path: str, new_text: str) -> None: ...
    def save_include_path(self) -> None: ...
    def restore_include_path(self) -> None: ...
    def add_to_include_path(self, include_path: Iterable[str]) -> None: ...
    def process_one_file(self, fname: str) -> None: ...
    def process_wildcards(self, fname: str) -> None: ...
    def process_file_list(self, file_name_list: str) -> None: ...
    def process_arguments(self, args: Sequence[str]) -> None: ...
    def callable_main(self, argv: Sequence[str]) -> None: ...
    def main(self, argv: Sequence[str]) -> int: ...

# ################################ FUNCTIONS ###################################

def find_cog_source(
    frame_summary: Iterable[_FrameSummary],
    prologue: str,
) -> Iterator[_FrameSummary]: ...
def main() -> int: ...
