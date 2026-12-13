"""Integrity check and optional regeneration of the five manuscript plots."""
from pathlib import Path
import hashlib, sys
ROOT=Path(__file__).resolve().parent
for line in (ROOT/'SHA256SUMS.txt').read_text('utf8').splitlines():
    h,n=line.split('  ',1)
    if hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h:raise ValueError('File changed: '+n)
print('All files match the supplied manifest')
if '--figures' in sys.argv:
    sys.path.insert(0,str(ROOT))
    from scripts.build_v05_manuscript_figures import plot
    (ROOT/'manuscript').mkdir(exist_ok=True)
    plot()
    files=sorted((ROOT/'manuscript/figures').glob('Fig*.png'))
    if len(files)!=5:raise ValueError('Expected five figures')
    for f in files:print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
