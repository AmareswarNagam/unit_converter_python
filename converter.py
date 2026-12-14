unit_to_meter = {
    "m": 1,
    "cm": 0.01,
    "km": 1000,
    "mm": 0.001
}

meter_to_unit = {
    "m": 1,
    "cm": 100,
    "km": 0.001,
    "mm": 1000
}

unit_to_gram = {
    "g": 1,
    "mg": 0.001,
    "kg": 1000
}

gram_to_unit = {
    "g": 1,
    "kg": 0.001,
    "mg": 1000
}

temp_conversion_lookup = {
    ("°C", "°F"): lambda c: (c * 9 / 5) + 32,
    ("°F", "°C"): lambda f: (f - 32) * 5 / 9,
    ("°C", "K"): lambda c: c + 273.15,
    ("K", "°C"): lambda k: k - 273.15,
    ("°F", "K"): lambda f: (f - 32) * 5 / 9 + 273.15,
    ("K", "°F"): lambda k: (k - 273.15) * 9 / 5 + 32,
}

def convert_length(length: float, convert_from: str, convert_to: str):
    if convert_from == convert_to:
        return length
    length_meter = length * unit_to_meter[convert_from]
    if convert_to == "m":
        return length_meter
    return length_meter * meter_to_unit[convert_to]

def convert_weight(weight: float, convert_from: str, convert_to: str):
    if convert_from == convert_to:
        return weight
    weight_gram = weight * unit_to_gram[convert_from]
    if convert_to == "g":
        return weight_gram
    return weight_gram * gram_to_unit[convert_to]

def convert_temp(temp: float, convert_from: str, convert_to: str) -> float:
    if convert_from == convert_to:
        return temp

    converter_temp = temp_conversion_lookup.get((convert_from, convert_to))
    return converter_temp(temp) # type: ignore