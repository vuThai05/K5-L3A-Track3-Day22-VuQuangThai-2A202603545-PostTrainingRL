"""Score JSON inventory answers, rejecting duplicate keys and non-integers."""
import json


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate key')
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError(f'invalid JSON constant: {value}')


def verify_json(text: str, answer: int) -> float:
    if not isinstance(text, str) or type(answer) is not int:
        return 0.0
    try:
        data = json.loads(text, object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
    except (ValueError, RecursionError):
        return 0.0
    return float(isinstance(data, dict) and type(data.get('net_quantity')) is int
                 and data['net_quantity'] == answer)
