"""Split tasks and calibrate offline group sampling."""
import ast
import json
import math
import re
from collections import defaultdict, deque

from rlvr.prompting import prompt_hash


def expr_fingerprint(expr: str) -> str:
    if not isinstance(expr, str):
        raise TypeError('expr must be a string')
    if not re.fullmatch(r'[0-9+*()\-\s]+', expr):
        raise ValueError('invalid expression')
    tokens = list(re.finditer(r'[0-9]+|[()+*\-]', expr))
    for i, token in enumerate(tokens):
        if token.group() == '-' and (i == 0 or tokens[i-1].group() in ('(', '+', '-', '*')):
            if i + 1 == len(tokens) or not tokens[i+1].group().isdigit() or token.end() != tokens[i+1].start():
                raise ValueError('unary minus must precede a literal')
    # Python rejects leading zeroes; normalize each integer literal first.
    normalized = re.sub(r'[0-9]+', lambda m: str(int(m.group())), expr.strip())
    try:
        tree = ast.parse(normalized, mode='eval')
    except (SyntaxError, ValueError) as exc:
        raise ValueError('invalid expression') from exc
    def canonical(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return str(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant) and type(node.operand.value) is int:
            return str(-node.operand.value)
        if isinstance(node, ast.BinOp) and type(node.op) in (ast.Add, ast.Sub, ast.Mult):
            left, right = canonical(node.left), canonical(node.right)
            if type(node.op) in (ast.Add, ast.Mult):
                left, right = sorted((left, right))
            op = {ast.Add: '+', ast.Sub: '-', ast.Mult: '*'}[type(node.op)]
            return f'({left}{op}{right})'
        raise ValueError('invalid expression')
    return canonical(tree.body)


def build_splits(rows: list[dict], heldout_families: tuple[str, ...]) -> dict[str, list[dict]]:
    if not isinstance(rows, list) or not isinstance(heldout_families, (tuple, list)) or any(not isinstance(x, str) or not x for x in heldout_families):
        raise ValueError('invalid input')
    checked = []
    for row in rows:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k] for k in ('id', 'family', 'expr')) or not isinstance(row.get('prompt'), list) or row.get('split') not in ('train_pool', 'dev', 'heldout'):
            raise ValueError('invalid row')
        if row['family'] not in heldout_families and row['split'] not in ('train_pool', 'dev'):
            raise ValueError('invalid split')
        try:
            fingerprint, hashed = expr_fingerprint(row['expr']), prompt_hash(row['prompt'])
            serialized = json.dumps(row, ensure_ascii=False, sort_keys=True)
        except (TypeError, ValueError) as exc:
            raise ValueError('invalid row') from exc
        split = 'heldout' if row['family'] in heldout_families else row['split']
        checked.append((row['id'], {'heldout': 0, 'dev': 1, 'train_pool': 2}[split], serialized, split, row, fingerprint, hashed))
    result = {k: [] for k in ('train_pool', 'dev', 'heldout')}
    ids, fingerprints, hashes = set(), set(), set()
    for ident, _, _, split, row, fingerprint, hashed in sorted(checked, key=lambda x: x[:3]):
        if ident in ids or fingerprint in fingerprints or hashed in hashes:
            continue
        ids.add(ident); fingerprints.add(fingerprint); hashes.add(hashed)
        result[split].append(row)
    return result


def zero_std_prob(p: float, G: int) -> float:
    if isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p <= 1 or type(G) is not int or G < 1:
        raise ValueError('invalid probability or group size')
    return float(p**G + (1-p)**G)


def _validate_passrates(passrates):
    if not isinstance(passrates, list):
        raise ValueError('invalid passrates')
    seen = set()
    for row in passrates:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k] for k in ('id', 'family')) or type(row.get('c')) is not int or not 0 <= row['c'] <= 8 or ('n' in row and (type(row['n']) is not int or row['n'] != 8)) or row['id'] in seen:
            raise ValueError('invalid passrate')
        seen.add(row['id'])


def select_training_ids(passrates: list[dict], n: int = 240, lo: int = 1, hi: int = 7, per_family: bool = True) -> list[str]:
    if any(type(x) is not int for x in (n, lo, hi)) or n < 0 or not 0 <= lo <= hi <= 8 or type(per_family) is not bool:
        raise ValueError('invalid parameters')
    _validate_passrates(passrates)
    eligible = sorted((r for r in passrates if lo <= r['c'] <= hi), key=lambda r: (abs(r['c']-4), r['id']))
    if len(eligible) < n:
        raise ValueError('not enough rows')
    if not per_family:
        return [r['id'] for r in eligible[:n]]
    families = defaultdict(deque)
    for row in eligible:
        families[row['family']].append(row['id'])
    selected = []
    while len(selected) < n:
        for family in sorted(families):
            if families[family] and len(selected) < n:
                selected.append(families[family].popleft())
    return selected


def predict_zero_std(passrates: list[dict], ids: list[str], G: int = 8) -> float:
    _validate_passrates(passrates)
    zero_std_prob(0, G)
    if not isinstance(ids, list) or any(not isinstance(i, str) or not i for i in ids) or len(ids) != len(set(ids)):
        raise ValueError('invalid ids')
    by_id = {r['id']: r['c'] for r in passrates}
    if any(i not in by_id for i in ids):
        raise ValueError('unknown id')
    return sum(zero_std_prob(by_id[i]/8, G) for i in ids) / len(ids) if ids else 0.0
