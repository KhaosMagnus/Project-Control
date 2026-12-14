"""Exact Git custody check for PCM-REL-003-IQA-001."""
import hashlib
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys

repo,product,out=(Path(p).resolve() for p in sys.argv[1:])
pin='7d7365d93a396aa2cd10b5941da4149d8a3f6de5'
parent='32b3ea0d2752c34b06df84f384b7028d0294b2e6'
root='bootstrap/successor/'
manifest=root+'MANIFEST.sha256'
expected={
 root+'START_HERE.md':'200015eccb221d40a78a08ab4841aafcd1c6a5dc',
 root+'templates/BOOTSTRAP_RETURN.md':'0255d23066cca307cedbf952689bc4d47e302bdf',
 manifest:'364fb7d26e57052c7914fc8c28785c71b1c96926',
}
def git(*args):
    return subprocess.check_output(['git','-C',repo,*args])
def at(ref,path):
    return git('show',f'{ref}:{path}')
def sha(data):
    return hashlib.sha256(data).hexdigest()
def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def get_tree(rev):
    result={}
    for row in git('ls-tree','-rl',rev).decode().splitlines():
        attrs,path=row.split('\t',1)
        mode,kind,oid,size=attrs.split()
        assert (mode,kind)==('100644','blob')
        result[path]=(oid,int(size))
    return result
old,cur=get_tree(parent),get_tree(pin)
assert git('rev-list','--parents','-1',pin).decode().split()==[pin,parent]
assert git('rev-parse',pin+'^{tree}').decode().strip()=='8d178111845c062db7fc80412e86c55145db7af0'
assert git('rev-parse',parent+'^{tree}').decode().strip()=='71e68141eee1077514a43fd9ab9ee231dce59cb3'
assert set(old)==set(cur) and len(cur)==17
assert {p:cur[p][0] for p in cur if cur[p]!=old[p]}==expected
assert cur[root+'protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md'][0]=='c798b860205fd777d0b875bb84527e1ac90e0ae9'
assert cur[root+'transfer/validate_transfer.py'][0]=='3db949e8038833ac2e686df24b477cea4b6e04c4'
assert all(p.is_dir() or (p.is_file() and not p.is_symlink()) for p in product.rglob('*'))
assert {p.relative_to(product).as_posix() for p in product.rglob('*') if p.is_file()}==set(cur)
data={p:(product/p).read_bytes() for p in cur}
assert all(data[p]==at(pin,p) and (blob(data[p]),len(data[p]))==cur[p] for p in cur)
print('Exact parent, both trees, 17 regular paths, three allowed modifications, fourteen unchanged blobs, no adds or deletions; extracted files 17/17 byte-identical.')
lines=data[manifest].decode().splitlines()
inputs={p.removeprefix(root):sha(d) for p,d in data.items() if p.startswith(root) and p!=manifest}
assert len(inputs)==15 and lines==[f'{digest}  {p}' for p,digest in sorted(inputs.items())]
old_lines=dict(row.split('  ',1)[::-1] for row in at(parent,manifest).decode().splitlines())
assert set(old_lines)==set(inputs)
assert {p for p in inputs if inputs[p]!=old_lines[p]}=={'START_HERE.md','templates/BOOTSTRAP_RETURN.md'}
assert sha(data[manifest])=='a152ba510eb3bda800ae9245c292142b317c1176438b247223e8d6d2057b21c1'
print(f'Internal manifest 15/15 hashes, two changed input entries, SHA-256 {sha(data[manifest])}')
def anchors(raw):
    return {re.sub(r'[^\w-]','',s.lower().strip().replace(' ','-')) for s in re.findall(r'^#{1,6} +(.+)$',raw.decode(),re.M)}
n=0
external=set()
for p,v in data.items():
    if not p.endswith('.md'): continue
    targets=re.findall(r'\[[^\]\n]+\]\(([^\s)]+)\)',v.decode())
    for x in targets:
        if '://' in x:
            external.add((p,x)); continue
        path,fragment_sep,fragment=x.partition('#')
        dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),path)) if path else p
        assert dest in data,(p,x)
        if fragment_sep: assert fragment in anchors(data[dest]),(p,x)
        n+=1
assert all(p not in expected for p,_ in external)
print(f'{n} relative link occurrences verified including anchors. All {len(external)} external link occurrences are in identical files; no new mandatory dependencies.')
out.write_text('path\tmode\tblob\tbytes\tsha256\tdelta\n'+''.join(f'{p}\t100644\t{cur[p][0]}\t{cur[p][1]}\t{sha(data[p])}\t{"M" if p in expected else "="}\n' for p in sorted(cur)))
ref='309ec2361f7ba7015003d461d6c87570a2c2fed7'
base='PCM-REL-003/results/'
old_manifest=at(ref,base+'MANIFEST.sha256')
assert blob(old_manifest)=='0389e4ece08646ceed296b9d20019a7071abd974'
author_rows=old_manifest.decode().splitlines()
assert len(author_rows)==9
for row in author_rows:
    sh,path=row.split('  ',1)
    assert sha(at(ref,base+path))==sh
for path,oid in {
    'REPORT.md':'dac39aa5e9c556fb81010288b86bdbb4a338c6f0',
    'focused_checks.py':'2844c86b8d5a50ac15dfe1422af14ba52feaaa2f',
    'RETURN_FIELD_MATRIX.tsv':'c3713689f4959a29728081c47f07f337a16cfe59',
}.items():
    assert blob(at(ref,base+path))==oid
wire_ref='dd601641bf308e9e1c1428fd47674ce2a7c536ee'
wire_path='PCM-REL-003/transfer/REPORT_ENVELOPE.json'
wire=at(wire_ref,wire_path)
assert blob(wire)=='a3fd327860aeea516f4f6a0c9a7e169d342e73cf'
assert sha(wire)==at(wire_ref,wire_path+'.sha256').decode().split()[0]
for item in json.loads(wire)['artifacts']:
    raw=at(item['revision'],item['locator'].split('/'+item['revision']+'/',1)[1])
    assert len(raw)==item['bytes'] and sha(raw)==item['sha256']
print('Author evidence 9/9, report/fixture/matrix pins, complete wire, sidecar and pinned report artifacts independently verified. Author harness not used as QA oracle.')
