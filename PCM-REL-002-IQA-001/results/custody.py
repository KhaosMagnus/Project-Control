import base64
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import tarfile
import unicodedata

root=Path(__file__).resolve().parent
repo=root.parent/'pcm-rel2.git'
rd='50d388d978cdf281154afe46add597196e29a1ca'
pin='32b3ea0d2752c34b06df84f384b7028d0294b2e6'
product='bootstrap/successor/'
protocol=product+'protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md'
manifest=product+'MANIFEST.sha256'
def git(*args): return subprocess.check_output(['git','-C',repo,*args])
def at(revision,path): return git('show',f'{revision}:{path}')
def sha(data): return hashlib.sha256(data).hexdigest()
def blob(data): return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def tree(rev):
    pairs={}
    for row in git('ls-tree','-rl',rev).decode().splitlines():
        attr,path=row.split('\t')
        mode,kind,oid,length=attr.split()
        assert kind=='blob'
        pairs[path]=(mode,oid,int(length))
    return pairs

before,after=tree(rd),tree(pin)
assert git('rev-list','--parents','-1',pin).decode().split()==[pin,rd]
assert git('rev-parse',pin+'^{tree}').decode().strip()=='71e68141eee1077514a43fd9ab9ee231dce59cb3'
removed={'bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip','bootstrap/dist/successor/PROJECT_CONTROL_BOOTSTRAP-v2.0.0.zip.sha256','tools/build_portable.py','tests/test_build_portable.py','tests/test_transfer_contract.py'}
edited={'README.md',protocol}|{product+p+'.md' for p in ['CHANGELOG','MIGRATION','PACKAGE_METADATA','START_HERE','VERSIONING_POLICY']}
assert set(before)-set(after)==removed and set(after)-set(before)=={manifest}
assert {p for p in set(before)&set(after) if before[p]!=after[p]}==edited
assert len(after)==17 and len(before)==21
assert all(mode=='100644' for mode,_,_ in after.values())
print('One exact parent RD. Tree, 17 files mode 100644, 7 edits, 1 addition, 5 removals, and 9 unchanged blobs verified.')
direct={p:base64.b64decode("".join(encoded.splitlines()),validate=True) for p,oid,encoding,encoded in json.loads((root/'input/pinned.json').read_bytes())}
assert len(direct)==17
def safe(path):
    p=PurePosixPath(path)
    return bool(path and not p.is_absolute() and p.as_posix()==path and '\\' not in path and
                '..' not in p.parts and not any(ord(c)<32 for c in path))
def same_set(values):
    assert all(safe(p) for p in values)
    aliases=[unicodedata.normalize('NFC',p).casefold() for p in values]
    assert len(aliases)==len(set(aliases))
    assert set(values)==set(after)

def read_snapshot(path,wrapped):
    rows={}
    with tarfile.open(path,'r:*') as archive:
        members=archive.getmembers()
        roots={PurePosixPath(m.name).parts[0] for m in members}
        if wrapped:
            assert len(roots)==1 and '32b3ea0' in next(iter(roots))
        dirs=set()
        for m in members:
            assert safe(m.name)
            if m.isdir():
                assert m.name not in dirs
                dirs.add(m.name)
                continue
            assert m.isfile() and not m.issym() and not m.islnk()
            part=m.name.split('/',1)[1] if wrapped else m.name
            assert safe(part) and part not in rows
            rows[part]=archive.extractfile(m).read()
    return rows
native=read_snapshot(root/'input/github-native.tar.gz',True)
independent=read_snapshot(root/'input/native-git.tar',False)
assert native==independent==direct
same_set(direct)
for label,alter in {
    'missing':list(direct)[1:],
    'extra':[*direct,'dev.cfg'],
    'traversal':[*direct,'../README.md'],
    'duplicate':[*direct,'README.md'],
    'case collision':[*direct,'readme.md'],
    'absolute':[*direct,'/README.md'],
    'ambiguous separators':[*direct,'bootstrap\\successor\\note.md'],
}.items():
    try: same_set(alter)
    except AssertionError: print('NEGATIVE rejected:',label)
    else: raise AssertionError(label)
local=root/'received-folder'
assert not local.exists()
for path,data in independent.items():
    out=local/path
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_bytes(data)
assert not (local/'.git').exists()
rows=['path\tmode\tblob\tbytes\tsha256\tdelta']
for path,data in sorted(direct.items()):
    mode,oid,size=after[path]
    assert blob(data)==oid and len(data)==size and at(pin,path)==data and (local/path).read_bytes()==data
    rows.append(f'{path}\t{mode}\t{oid}\t{size}\t{sha(data)}\t{"M" if path in edited else "A" if path==manifest else "="}')
(root/'results/INVENTORY.tsv').write_text('\n'.join(rows)+'\n')
print('17/17 exact per-file matches across base64 direct files at pin, GitHub native source snapshot and local independent folder from local Git archive; no .git in delivered folder.')
lines=direct[manifest].decode().splitlines()
inputs={p.removeprefix(product):sha(data) for p,data in direct.items() if p.startswith(product) and p!=manifest}
assert len(inputs)==15
assert lines==[f'{digest}  {p}' for p,digest in sorted(inputs.items())]
assert sha(direct[manifest])=='4ca78f48e8b5c72f263ac61647690dba3a030e7461b0d64498cfc6595b13dc26'
print('Internal manifest 15/15, exact lexical order. README and manifest independently matched to Git tree.')

def anchors(text):
    out=set()
    for m in re.finditer(r'^#{1,6}\s+(.*)$',text,re.M):
        x=m[1].lower().strip().replace(' ','-')
        x=re.sub(r'[^\w-]','',x,flags=re.UNICODE)
        out.add(x)
    return out
relative=external=0
for path,body in direct.items():
    if not path.endswith('.md'): continue
    for link in re.findall(r'\[[^\]\n]+\]\(([^\s)]+)\)',body.decode()):
        if '://' in link:
            assert 'github.com/KhaosMagnus/Project-Control/blob/0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e/' in link
            external+=1
            continue
        dst,sep,fragment=link.partition('#')
        dest=posixpath.normpath(posixpath.join(posixpath.dirname(path),dst)) if dst else path
        assert dest in direct,(path,link)
        if sep: assert fragment in anchors(direct[dest].decode()),(path,link)
        relative+=1
print(f'{relative} Markdown relative link occurrences and all fragments resolve. {external} optional historical external occurrences.')
cut=b'## 16. Adoption constraints'
assert at(rd,protocol).split(cut,1)[0]==direct[protocol].split(cut,1)[0]
start=b'A new project MUST establish'
a=at(rd,protocol).split(start,1)[1].split(b'## 17.',1)[0]
b=direct[protocol].split(start,1)[1].split(b'## 17.',1)[0]
assert a==b
assert direct[protocol].split(b'## 17.',1)[1].replace(b'Use the [entry guide](../START_HERE.md) to prepare authorized governance work',b'Use `START_HERE.md` to prepare authorized governance initialization')==at(rd,protocol).split(b'## 17.',1)[1]
print('Protocol §§0–15 identical; original mandates in §16 identical with additions; §17 only guide link/route wording.')
author='b1937dcba349f5996fef2db35a5240976c2a03c1'
p='PCM-REL-002/results/'
lines=at(author,p+'MANIFEST.sha256').decode().splitlines()
assert len(lines)==10
for line in lines:
    d,n=line.split('  ')
    assert sha(at(author,p+n))==d
assert blob(at(author,p+'REPORT.md'))=='08d2de54509709577df98f1f5b67de2918faa0e5'
wire=at('dd6d6c20061b4557eca0d9ea5ee232e6763fce53','PCM-REL-002/transfer/REPORT_ENVELOPE.json')
assert blob(wire)=='76d69d2df09c02254100840e2f9046acc923dc2d'
for item in json.loads(wire)['artifacts']:
    data=at(item['revision'],item['locator'].split('/'+item['revision']+'/',1)[1])
    assert len(data)==item['bytes'] and sha(data)==item['sha256']
print('Author evidence 10/10, full envelope and referenced bytes verified; run independently below.')
