from itertools import permutations


class Collection:

    @staticmethod
    def contains(s, e):
        """Return how many times e occurs in s."""
        return sum(1 for item in s if item == e)

    @staticmethod
    def zip(s, p):
        """Pair corresponding elements from two collections."""
        return list(zip(s, p))

    @staticmethod
    def pset(s):
        """Return the power set as a list of lists."""
        result = [[]]

        for item in s:
            result += [subset + [item] for subset in result]

        return result

    @staticmethod
    def pset_gen(s):
        """Generate the power set one subset at a time."""
        for subset in Collection.pset(s):
            yield subset

    @staticmethod
    def perm(p):
        """Return all permutations as a list of tuples."""
        return list(permutations(p))

    @staticmethod
    def perm_gen(p):
        """Generate permutations one at a time."""
        yield from permutations(p)
