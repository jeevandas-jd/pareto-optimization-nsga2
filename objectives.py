# objectives.py

def objective1(x):
    """Minimize f1"""
    return x ** 2


def objective2(x):
    """Minimize f2"""
    return (x - 2) ** 2


def evaluate_population(population):
    return [(x, objective1(x), objective2(x)) for x in population]
