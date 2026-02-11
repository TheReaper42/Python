from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a character with a health state."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """
        Initializes a Character instance.

        Args:
            first_name (str): The character's first name.
            is_alive (bool, optional): Initial health state. Defaults to True.
        """
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """
        Abstract method to change the character's state to dead.
        This method should be implemented by subclasses to set
        is_alive to False.
        """
        pass


class Stark(Character):
    """A Stark character, inherits from Character."""

    def die(self):
        """Sets the character's state to dead by changing is_alive to False."""
        self.is_alive = False
