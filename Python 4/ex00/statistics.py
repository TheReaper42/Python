def ft_statistics(*args, **kwargs):
    if not args:
        for _ in kwargs:
            print("ERROR")
        return

    try:
        data = [float(x) for x in args]
    except (TypeError, ValueError):
        print("ERROR")
        return

    data.sort()
    n = len(data)

    mean = sum(data) / n

    def calc_median():
        mid = n // 2
        if n % 2 == 0:
            return (data[mid - 1] + data[mid]) / 2
        return int(data[mid])

    def calc_quartile():
        q1 = data[int(n * 0.25)]
        q3 = data[int(n * 0.75)]
        return [float(q1), float(q3)]

    def calc_variance():
        return sum((x - mean) ** 2 for x in data) / n

    def calc_std():
        return calc_variance() ** 0.5

    operations = {
        "mean": lambda: mean,
        "median": calc_median,
        "quartile": calc_quartile,
        "var": calc_variance,
        "std": calc_std,
    }

    for op in kwargs.values():
        if op not in operations:
            continue

        result = operations[op]()
        print(f"{op} : {result}")
