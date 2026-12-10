import random

class DirtyDataHelper:

    @staticmethod
    def maybe_null(value, rate: float):
        return None if random.random() < rate else value

    @staticmethod
    def corrupt_email(email: str, rate: float) -> str:
        return f"  {email.upper()}  " if random.random() < rate else email

    @staticmethod
    def maybe_negative(value: int | float, rate: float) -> int | float:
        return -abs(value) if random.random() < rate else value

    @staticmethod
    def corrupt_text(value: str | None, rate: float) ->str | None:
        if value and random.random() < rate:
            return f"  {value.lower()} "
        return value