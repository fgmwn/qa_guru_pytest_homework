from dataclasses import dataclass


@dataclass(frozen=True)
class Account:
    login: str
    password: str
