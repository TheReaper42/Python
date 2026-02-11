from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Represents King Joffrey Baratheon."""

    @property
    def eyes(self):
        """Gets eye color."""
        return self._eyes

    @eyes.setter
    def eyes(self, value):
        """Sets eye color."""
        self._eyes = value

    @property
    def hairs(self):
        """Gets hair color."""
        return self._hairs

    @hairs.setter
    def hairs(self, value):
        """Sets hair color."""
        self._hairs = value

    # compatibility with tester
    def set_eyes(self, value):
        self.eyes = value

    def get_eyes(self):
        return self.eyes

    def set_hairs(self, value):
        self.hairs = value

    def get_hairs(self):
        return self.hairs
