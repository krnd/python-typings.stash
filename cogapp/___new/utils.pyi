from contextlib import contextmanager
from typing import IO, Iterator, Protocol

from _typeshed import ReadableBuffer, StrPath, SupportsWrite

# ################################ TYPING ######################################

class _HashObject(Protocol):
    def update(self, data: ReadableBuffer, /) -> None: ...
    def digest(self) -> bytes: ...
    def hexdigest(self) -> str: ...

# ################################ GLOBALS #####################################

# functools.partial(hashlib.md5, usedforsecurity=False)
def md5(string: ReadableBuffer = b"") -> _HashObject: ...

# ################################ UTILITIES ###################################

class Redirectable:
    stdout: SupportsWrite[str]
    stderr: SupportsWrite[str]
    def __init__(self) -> None: ...
    def set_output(
        self,
        stdout: SupportsWrite[str] | None = None,
        stderr: SupportsWrite[str] | None = None,
    ) -> None: ...
    def prout(self, s: str, end: str = "\n") -> None: ...
    def prerr(self, s: str, end: str = "\n") -> None: ...

class NumberedFileReader:
    f: IO[str]
    n: int
    def __init__(self, f: IO[str]) -> None: ...
    def readline(self) -> str: ...
    def linenumber(self) -> int: ...

@contextmanager
def change_dir(new_dir: StrPath) -> Iterator[None]: ...
