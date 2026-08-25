from typing import Mapping, TypeAlias

from _typeshed import StrPath

# ################################ TYPING ######################################

_FileTree: TypeAlias = Mapping[str, "str | bytes | _FileTree"]

# ################################ FILETREE ####################################

def make_files(d: _FileTree, basedir: StrPath = ".") -> None: ...
def remove_files(d: _FileTree, basedir: StrPath = ".") -> None: ...
