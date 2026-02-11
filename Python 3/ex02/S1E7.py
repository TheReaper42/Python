from S1E9 import Character


class Baratheon(Character):
    """Represents the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """
        Initializes a Baratheon character.

        Args:
            first_name (str): The character's first name.
            is_alive (bool, optional): Life state of the character.
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def die(self):
        """Kills the character by setting is_alive to False."""
        self.is_alive = False

    def __str__(self):
        """Returns a string representation of the Baratheon family."""
        return "Vector: ('Baratheon', 'brown', 'dark')"

    def __repr__(self):
        """Returns the same string representation as __str__."""
        return self.__str__()


class Lannister(Character):
    """Represents the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """
        Initializes a Lannister character.

        Args:
            first_name (str): The character's first name.
            is_alive (bool, optional): Life state of the character.
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """Kills the character by setting is_alive to False."""
        self.is_alive = False

    def __str__(self):
        """Returns a string representation of the Lannister family."""
        return "Vector: ('Lannister', 'blue', 'light')"

    def __repr__(self):
        """Returns the same string representation as __str__."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """
        Creates a new Lannister character using a class method.

        Args:
            first_name (str): The character's first name.
            is_alive (bool) : Life state of the character.

        Returns:
            Lannister: A new Lannister instance.
        """
        return cls(first_name, is_alive)
