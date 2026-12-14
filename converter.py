unit_to_meter = {
    "meter": 1,
    "centimeter": 0.01,
    "kilometer": 1000,
    "millimeter": 0.001
}

meter_to_unit = {
    "meter": 1,
    "centimeter": 100,
    "kilometer": 0.001,
    "millimeter": 1000
}

unit_to_gram = {
    "gram": 1,
    "milligram": 0.001,
    "kilogram": 1000
}

gram_to_unit = {
    "gram": 1,
    "kilogram": 0.001,
    "milligram": 1000
}


def convert_length(length: float, convert_from: str, convert_to: str):
    if convert_from == convert_to:
        return length
    length_meter = length * unit_to_meter[convert_from]
    if convert_from == "meter":
        return length_meter
    return length_meter * meter_to_unit[convert_to]

def convert_weight(weight: float, convert_from: str, convert_to: str):
    if convert_from == convert_to:
        return weight
    weight_gram = weight * unit_to_gram[convert_from]
    if convert_from == "meter":
        return weight_gram
    return weight_gram * gram_to_unit[convert_to]
