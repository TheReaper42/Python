def callLimit(limit: int):
    """
    Creates a decorator that limits the number of calls to a function.
    """
    count = 0

    def callLimiter(function):
        """
        Decorator that wraps the function to limit its calls.
        """
        def limit_function(*args, **kwargs):
            """
            Calls the function if the call limit is not exceeded.
            Prints an error message otherwise.
            """
            nonlocal count
            if count >= limit:
                print(f"Error: {function} call too many times")
                return
            count += 1
            return function(*args, **kwargs)

        return limit_function

    return callLimiter
