"""Limit the pre-existing Pages presentation recipes to their original inputs.
Do not downsize, quantize or change the file format of new or replaced media.
"""
from pathlib import Path
import hashlib, sys

def main():
    baseline=Path(__file__).with_name('display-inputs.tsv')
    known=dict(line.split('\t',1) for line in baseline.read_text('utf8').splitlines())
    for raw in sys.stdin.buffer.read().split(b'\0'):
        if not raw: continue
        file=Path(raw.decode('utf8'))
        key=file.relative_to('_site').as_posix()
        if key not in known or file.is_symlink(): continue
        content=file.read_bytes()
        oid=hashlib.sha1(f'blob {len(content)}\0'.encode()+content).hexdigest()
        if oid==known[key]:
            # Never overwrite a replacement JPEG with a historical PNG alias.
            if key.endswith('.png') and file.with_suffix('.jpg').exists():
                other=Path(key).with_suffix('.jpg')
                b=other.read_bytes()
                if hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()!=known.get(other.as_posix()):
                    continue
            sys.stdout.buffer.write(raw+b'\0')

if __name__=='__main__':main()

