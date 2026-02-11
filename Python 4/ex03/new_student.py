import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """
    Generates a random string of 15 lowercase letters.
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """
    Represents a student with an automatically generated login and ID.
    """
    name: str
    surname: str
    active: bool = field(default=True, init=False)
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self):
        """
        Initializes computed attributes after object creation.
        """
        self.login = (self.name[0] + self.surname).capitalize()
