"""Python 3.10+ standard library. Run next to the seven other downloads."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json

def check(ok, name):
    if not ok:
        raise ValueError(name)

def digest(b):
    return sha256(b).hexdigest()

base = Path(__file__).resolve().parent
raw = (base / 'manifest273.json').read_bytes()
check(digest(raw) == 'b07d14661b6396ad882a98d3551c15b1a90cf3052a5cefee6f1af3f24c6bffe7', 'manifest273.json')
manifest = json.loads(raw)
for file, expected in manifest['downloads'].items():
    check(digest((base / file).read_bytes()) == expected, file)
root = base / 'proof273'
root.mkdir()
sums = manifest['members']
def write(name, data):
    check(name in sums and digest(data) == sums[name], name)
    target = root / name
    check(target.resolve().is_relative_to(root), name)
    target.parent.mkdir(exist_ok=True, parents=True)
    with target.open('xb') as f:
        f.write(data)

for file in manifest['downloads']:
    if file.endswith('.zip'):
        with ZipFile(base / file) as volume:
            for entry in volume.infolist():
                write(entry.filename, volume.read(entry))
    else:
        write('psl316-q2-71/resolvent273/' + file, (base / file).read_bytes())
for dst, src in manifest['copies'].items():
    write(dst, (root / src).read_bytes())
for name, expected in sums.items():
    check(digest((root / name).read_bytes()) == expected, name)
print('Verified', len(sums)-1, 'files and SHA256SUMS in proof273')

