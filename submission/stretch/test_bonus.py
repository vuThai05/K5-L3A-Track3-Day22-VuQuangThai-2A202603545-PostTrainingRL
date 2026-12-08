"""Regression checks for the two CPU bonus exercises."""
import pytest

from submission.stretch.json_verifier import verify_json
from submission.stretch.dr_grpo import dr_grpo_loss


@pytest.mark.parametrize('text, expected', [
    ('{"net_quantity": 12}', 1.0),
    ('{"net_quantity": 12, "net_quantity": 12}', 0.0),
    ('{"net_quantity": true}', 0.0),
    ('{"net_quantity": 13}', 0.0),
    ('{"net_quantity": 12.0}', 0.0),
    ('{"net_quantity": 12, "note": {"x": 1, "x": 2}}', 0.0),
    ('{"net_quantity": 12, "note": NaN}', 0.0),
    ('{"net_quantity": 12} extra', 0.0),
])
def test_json_verifier(text, expected):
    assert verify_json(text, 12) == expected


def test_dr_grpo_fixed_length_normalization():
    # (−1 + 1 + 1 + 1) / (2 completions × max length 4) = 0.25.
    assert dr_grpo_loss([[-1], [1, 1, 1]], [[1], [1, 1, 1]], 4) == pytest.approx(0.25)
    assert dr_grpo_loss([[2, 100]], [[1, 0]], 4) == pytest.approx(0.5)


def test_dr_grpo_rejects_invalid_input():
    for losses, mask, limit in [([[1, 2]], [[1]], 2), ([[1]], [[True]], 1), ([[1, 2]], [[1, 1]], 1)]:
        with pytest.raises(ValueError):
            dr_grpo_loss(losses, mask, limit)
