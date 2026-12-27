"""Video 3.6: opening a pickle file can run code. Harmless: it only prints a sentence.

Never load a pickle file from somebody else to "see what happens".
"""
import io
import pickle


class NotReallyWeights:
    def __reduce__(self):                             # pickle runs this instruction when the file is opened
        return print, ("  >>> this ran while the file was being opened",)


class NumbersOnly(pickle.Unpickler):
    """The idea behind torch.load(..., weights_only=True): refuse everything that isn't plain data."""

    def find_class(self, module, name):
        raise pickle.UnpicklingError(f"refused to load {module}.{name}")


def load_numbers(data):
    return NumbersOnly(io.BytesIO(data)).load()


if __name__ == "__main__":
    good = pickle.dumps({"layer.0": [0.021, -0.113]})
    bad = pickle.dumps({"layer.0": [0.021, -0.113], "extra": NotReallyWeights()})

    print("normal load:")
    pickle.loads(bad)

    print("numbers only:")
    print("  good file:", load_numbers(good))
    try:
        load_numbers(bad)
    except pickle.UnpicklingError as e:
        print("  bad file: ", e)
    else:
        raise SystemExit("the bad file was accepted")
