"""Video 7.1: small errors multiply.  Run: python step_math.py"""


def all_right(per_step, steps):
    """Chance that every step was right, if the steps are independent."""
    return per_step ** steps


if __name__ == "__main__":
    print("steps   95% per step   99% per step")
    for n in (1, 5, 10, 15, 20):
        print(f"{n:>5}   {all_right(.95, n):>12.0%}   {all_right(.99, n):>12.0%}")
