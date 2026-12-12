"""Counting functions used by the final harmonic cutoff certificate."""
from decimal import Decimal, localcontext


def decimal_ratio(numerator, denominator, digits=60):
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(numerator)/Decimal(denominator))


def grouped_integer_values(values, start=0):
    groups = []
    for index in range(start, len(values)):
        value = values[index]
        if groups and groups[-1]["value"] == value:
            groups[-1]["last"] = index
        else:
            groups.append({"first": index, "last": index, "value": value})
    return groups


def unordered_band_count(first, last, excluded_i):
    last = min(last, excluded_i-1)
    if last < first:
        return 0
    length = last-first+1
    return length*excluded_i-(first+last)*length//2


def memory_record(entries):
    return {
        "entries": entries,
        "payload": [{"bytes_per_entry": width, "bytes": entries*width,
                     "MiB": decimal_ratio(entries*width, 2**20, 30),
                     "GiB": decimal_ratio(entries*width, 2**30, 30)}
                    for width in (32, 48, 64)],
    }
