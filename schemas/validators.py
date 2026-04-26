from typing import Annotated
from pydantic import BeforeValidator
from typing_extensions import TypeAlias


def empty_string_to_none(v: str | None) -> str | None:
    if isinstance(v, str) and not v.strip():
        return None
    else:
        return v

Description: TypeAlias = Annotated[str | None, BeforeValidator(empty_string_to_none)]