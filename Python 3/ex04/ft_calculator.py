class calculator:
    """
    Calculator class providing static methods for vector operations.
    """

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """
        Computes and prints the dot product of two vectors.
        """
        result = sum(x * y for x, y in zip(V1, V2))
        print(f"Dot product is: {result}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """
        Computes and prints the addition of two vectors.
        """
        result = [float(x) + float(y) for x, y in zip(V1, V2)]
        print(f"Add vector is: {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """
        Computes and prints the subtraction of two vectors.
        """
        result = [float(x) - float(y) for x, y in zip(V1, V2)]
        print(f"Sous vector is: {result}")
