"""Fixed-length token normalization for a Dr. GRPO-style objective."""
import math


def dr_grpo_loss(per_token: list[list[float]], mask: list[list[int]], max_length: int) -> float:
    """Divide the sum of active token losses by batch size times max length."""
    if type(max_length) is not int or max_length <= 0 or not isinstance(per_token, list) or not isinstance(mask, list) or len(per_token) != len(mask):
        raise ValueError('invalid batch or maximum length')
    total = 0.0
    for values, flags in zip(per_token, mask):
        if not isinstance(values, list) or not isinstance(flags, list) or len(values) != len(flags) or len(values) > max_length:
            raise ValueError('invalid row')
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in values) or any(type(f) is not int or f not in (0, 1) for f in flags):
            raise ValueError('invalid token or mask')
        total += sum(v for v, flag in zip(values, flags) if flag)
    return total / (len(per_token) * max_length) if per_token else 0.0
