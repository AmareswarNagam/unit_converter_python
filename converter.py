unit_to_meter = {
    "m": 1,
    "cm": 0.01,
    "km": 1000,
    "mm": 0.001,
    "mi": 1609.344,
    "in": 0.0254,
    "yd": 0.9144,
    "ft": 0.3048
}

meter_to_unit = {
    "m": 1,
    "cm": 100,
    "km": 0.001,
    "mm": 1000,
    "mi": 0.000621371,
    "in": 39.370079,
    "yd": 1.09361,
    "ft": 3.28084
}

unit_to_gram = {
    "g": 1,
    "mg": 0.001,
    "kg": 1000,
    "oz": 28.3495,
    "lb": 453.5924
}

gram_to_unit = {
    "g": 1,
    "kg": 0.001,
    "mg": 1000,
    "oz": 0.035274,
    "lb": 0.00220462
}

temp_conversion_lookup = {
    ("°C", "°F"): lambda c: (c * 9 / 5) + 32,
    ("°F", "°C"): lambda f: (f - 32) * 5 / 9,
    ("°C", "K"): lambda c: c + 273.15,
    ("K", "°C"): lambda k: k - 273.15,
    ("°F", "K"): lambda f: (f - 32) * 5 / 9 + 273.15,
    ("K", "°F"): lambda k: (k - 273.15) * 9 / 5 + 32,
}

time_conversion_lookup = {
    ("hrs", "min"): lambda hr: hr * 60,
    ("min", "hrs"): lambda min: min / 60,
    ("hrs", "sec"): lambda hr: hr * 3600,
    ("sec", "hrs"): lambda sec: sec / 3600,
    ("min", "sec"): lambda min: min * 60,
    ("sec", "min"): lambda sec: sec / 60,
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

def convert_time(time: int, convert_from: str, convert_to: str) -> float:
    if convert_from == convert_to:
        return time

    converter_time = time_conversion_lookup.get((convert_from, convert_to))
    return converter_time(time) # type: ignore
    