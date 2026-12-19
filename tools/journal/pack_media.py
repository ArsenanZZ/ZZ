"""Repack published image files only when exact integrity checks pass.
Always run on the disposable Pages staging tree, never on the working tree.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
import argparse, hashlib, json, os, shutil, struct, subprocess, tempfile, zlib
import optimize_gif

def decoded(im):
    im.load()
    return hashlib.sha256(im.tobytes()).digest()

def same_jpeg(src, dst):
    with Image.open(src, formats=['JPEG']) as a, Image.open(dst, formats=['JPEG']) as b:
        if a.format != 'JPEG' or b.format != 'JPEG' or a.size != b.size or a.mode != b.mode:
            return False
        if a.applist != b.applist or a.quantization != b.quantization or a.layer != b.layer:
            return False
        if any(a.info.get(k) != b.info.get(k) for k in ('exif','icc_profile','xmp','dpi','jfif_density','comment')):
            return False
        return decoded(a) == decoded(b)

def jpeg(path, dst, exe):
    with Image.open(path, formats=['JPEG']) as a:
        if a.format!='JPEG' or a.width*a.height>32_000_000 or a.mode not in ('L','RGB'):
            return False
        if any(b'MPF\x00' in s or b'MotionPhoto' in s or b'MicroVideo' in s for _,s in a.applist):
            return False
    with path.open('rb') as f:
        f.seek(-2,2)
        if f.read()!=b'\xff\xd9':return False
    proc=subprocess.run([exe,'-copy','all','-optimize','-progressive','-outfile',str(dst),str(path)],
                        stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=45)
    if proc.returncode or proc.stderr.strip() or not 0<dst.stat().st_size<path.stat().st_size:
        return False
    return same_jpeg(path,dst)

def chunk(name, data):
    return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data))

def png(path,dst):
    # Repack the existing filtered scanline stream, never change color or palette.
    data=path.read_bytes()
    if not data.startswith(b'\x89PNG\r\n\x1a\n') or not data.endswith(chunk(b'IEND',b'')):
        return False
    i=8;ids=[];start=end=None
    while i<len(data):
        n,tag=struct.unpack_from('>I4s',data,i)
        j=i+12+n
        body=data[i+8:j-4]
        if tag in (b'acTL',b'fcTL',b'fdAT') or chunk(tag,body)!=data[i:j]:return False
        if tag==b'IDAT':
            if not ids:start=i
            elif end!=i:return False
            ids.append(body);end=j
        i=j
    if not ids:return False
    decoder=zlib.decompressobj()
    pixels=decoder.decompress(b''.join(ids),48*1024**2)
    if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:return False
    compressed=zlib.compress(pixels,9)
    if len(compressed)+12>=end-start or zlib.decompress(compressed)!=pixels:return False
    dst.write_bytes(data[:start]+chunk(b'IDAT',compressed)+data[end:])
    return True

def single(path,exe):
    before=path.stat()
    kind=path.suffix.lower()
    if kind=='.gif':
        a,b,status=optimize_gif.optimize(path,apply=True,executable=shutil.which('gifsicle') or 'gifsicle')
        return a-b if status=='optimized' else 0
    if path.is_symlink() or not 2048<before.st_size<32*1024**2:return 0
    try:
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            to=Path(tmp)/('out'+kind)
            valid=png(path,to) if kind=='.png' else jpeg(path,to,exe)
            if valid:
                saving=before.st_size-to.stat().st_size
                if saving>0 and path.stat().st_mtime_ns==before.st_mtime_ns and os.path.samestat(before,path.stat()):
                    shutil.copystat(path,to)
                    os.replace(to,path)
                    return saving
    except Exception as e:
        print(f'Keep original {path}: {type(e).__name__}',flush=True)
    return 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--jobs',type=int,choices=(1,2,3,4),default=3)
    args=parser.parse_args()
    root=args.root.resolve()
    if root.name!='_site' or (root/'.git').exists() or not (root/'index.html').is_file():
        parser.error('Only isolated _site builds are supported')
    exe=shutil.which('jpegtran')
    if not exe:raise SystemExit('jpegtran not installed')
    files=sorted(p for p in root.rglob('*') if p.is_file() and not p.is_symlink())
    paths=[p for p in files if p.suffix.lower() in ('.png','.jpeg','.jpg','.gif')]
    total=sum(p.stat().st_size for p in files)
    saved=Counter();counts=Counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for p,n in zip(paths,pool.map(lambda f:single(f,exe),paths)):
            if n>0:
                saved[p.suffix.lower()]+=n
                counts[p.suffix.lower()]+=1
    after=sum(p.stat().st_size for p in files)
    assert total-after==sum(saved.values())
    report=dict(build=os.getenv('GITHUB_SHA','local'),bytes_before=total,
                bytes_after=after,bytes_saved=total-after,optimized=dict(counts),savings=dict(saved))
    print(json.dumps(report),flush=True)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            f.write('Lossless image pass\n\n'+json.dumps(report)+'\n\n')
    (root/'journal').mkdir(exist_ok=True)
    (root/'journal/image-savings.json').write_text(json.dumps(report)+'\n','utf8')
if __name__=='__main__':main()

