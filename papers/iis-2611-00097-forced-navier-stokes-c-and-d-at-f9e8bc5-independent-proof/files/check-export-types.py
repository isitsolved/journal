"""Compare exported goal types and project-level definitions without a full Lean environment."""
from functools import cache
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

EXPR_ID = re.compile(rb'(?:^\{|,)"ie":([0-9]+)(?:[,}])')
LEVEL_ID = re.compile(rb'(?:^\{|,)"il":([0-9]+)(?:[,}])')
PREFIX = "NavierStokes.Comparator."
EXPRESSION_FIELDS = {
    "app": ("fn", "arg"),
    "lam": ("type", "body"),
    "forallE": ("type", "body"),
    "letE": ("type", "value", "body"),
    "proj": ("struct",),
    "mdata": ("expr",),
}
BINDERS = {"lam", "forallE", "letE"}

def load_declarations(export, destination, wanted_theorems):
    names, declarations = {0: ""}, {}
    content = hashlib.sha256()
    with gzip.open(export, "rb") as compressed, destination.open("wb") as unpacked:
        for line in compressed:
            content.update(line)
            unpacked.write(line)
            if line.startswith(b'{"in":'):
                row = json.loads(line)
                piece = row.get("str", row.get("num"))
                prefix = names[piece["pre"]]
                child = piece.get("str", piece.get("i"))
                names[row["in"]] = f"{prefix}.{child}" if prefix else str(child)
            elif line.startswith((b'{"def":', b'{"thm":', b'{"inductive":')):
                kind, entry = next(iter(json.loads(line).items()))
                if kind == "inductive":
                    rows = [(category, row) for category, group in entry.items() for row in group]
                else:
                    rows = [(kind, entry)]
                for category, row in rows:
                    name = names[row["name"]]
                    if name in wanted_theorems or (name.startswith(PREFIX) and category != "thm"):
                        expressions = [row["type"]]
                        if category == "def":
                            expressions.append(row["value"])
                        if category == "recs":
                            expressions.extend(rule["rhs"] for rule in row["rules"])
                        declarations[name] = (category, tuple(names[i] for i in row["levelParams"]), expressions)
    return names, declarations, content.hexdigest()

def extract_expressions(path, required_ids):
    wanted_e, wanted_l = set(required_ids), set()
    expressions, levels = {}, {0: ("zero", None)}
    with subprocess.Popen(["tac", str(path)], stdout=subprocess.PIPE) as reverse:
        for line in reverse.stdout:
            expr = EXPR_ID.search(line)
            if expr and (index := int(expr[1])) in wanted_e:
                record = json.loads(line)
                del record["ie"]
                kind, data = next(iter(record.items()))
                expressions[index] = kind, data
                wanted_e.remove(index)
                wanted_e.update(data[field] for field in EXPRESSION_FIELDS.get(kind, ()) if data[field] not in expressions)
                if kind == "sort" and data not in levels:
                    wanted_l.add(data)
                elif kind == "const":
                    wanted_l.update(level for level in data["us"] if level not in levels)
            elif wanted_l:
                match = LEVEL_ID.search(line)
                if match and (index := int(match[1])) in wanted_l:
                    record = json.loads(line)
                    del record["il"]
                    kind, data = next(iter(record.items()))
                    levels[index] = kind, data
                    wanted_l.remove(index)
                    if kind == "succ" and data not in levels:
                        wanted_l.add(data)
                    elif kind in ("max", "imax"):
                        wanted_l.update(level for level in data if level not in levels)
        if reverse.wait() != 0:
            raise ValueError("could not reverse the export")
    if wanted_e or wanted_l:
        raise ValueError(f"unresolved expressions or levels: {wanted_e}, {wanted_l}")
    return expressions, levels

def fingerprints(names, expressions, levels, declarations):
    def digest(kind, data):
        payload = json.dumps([kind, data], sort_keys=True, ensure_ascii=False).encode()
        return hashlib.sha256(payload).hexdigest()

    @cache
    def level(index):
        kind, data = levels[index]
        if kind == "param":
            data = names[data]
        elif kind == "succ":
            data = level(data)
        elif kind in ("max", "imax"):
            data = [level(child) for child in data]
        return digest(kind, data)

    @cache
    def expression(index):
        kind, original = expressions[index]
        if kind == "const":
            data = [names[original["name"]], [level(i) for i in original["us"]]]
        elif kind == "sort":
            data = level(original)
        elif kind == "mdata":
            return expression(original["expr"])
        elif kind in EXPRESSION_FIELDS:
            data = dict(original)
            for field in EXPRESSION_FIELDS[kind]:
                data[field] = expression(data[field])
            if kind in BINDERS:
                del data["name"]
            elif kind == "proj":
                data["typeName"] = names[data["typeName"]]
        else:
            data = original
        return digest(kind, data)

    return {name: (kind, params, tuple(expression(i) for i in ids))
            for name, (kind, params, ids) in declarations.items()}

bundle = Path(sys.argv[1])
manifest = json.loads((bundle / "manifest.json").read_text())
targets = set(manifest["theorems"])
results = {}
with TemporaryDirectory(dir=sys.argv[2]) as temporary:
    path = Path(temporary) / "export.ndjson"
    for role, entry in manifest["certificates"].items():
        names, declarations, digest = load_declarations(bundle / entry["file"], path, targets)
        if digest != entry["uncompressed_sha256"]:
            raise ValueError(f"{role} file differs from the pinned export")
        needed = {i for _, _, ids in declarations.values() for i in ids}
        expressions, levels = extract_expressions(path, needed)
        results[role] = fingerprints(names, expressions, levels, declarations)
        print(f"{role}: {len(declarations)} target or project-level declarations", flush=True)
challenge = results["challenge"]
solution = results["solution"]
if not targets <= challenge.keys() & solution.keys():
    raise ValueError("the declared challenge or solution does not export both theorem targets")
shared = challenge.keys() & solution.keys()
differences = [name for name in sorted(shared) if challenge[name] != solution[name]]
if differences:
    raise ValueError(f"exported declarations differ: {differences}")
print(f"Matching canonical fingerprints in {len(shared)} shared declarations")
for target in sorted(targets):
    print(f"{target} {challenge[target][2][0]}")
print("Challenge-only local declarations:", sorted(challenge.keys() - solution.keys()))
print("Solution-only local declarations:", sorted(solution.keys() - challenge.keys()))
