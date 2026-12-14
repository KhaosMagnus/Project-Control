"""Independent synthetic oracles; run only against a fresh local directory."""
from dataclasses import dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

product,tmp,out=(Path(p).resolve() for p in sys.argv[1:])
tmp.mkdir()
p=product/'bootstrap/successor'
guide=(p/'START_HERE.md').read_text()
template=(p/'templates/BOOTSTRAP_RETURN.md').read_text()
protocol=(p/'protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md').read_text()
checker=runpy.run_path(str(p/'transfer/validate_transfer.py'))
new_pin='7d7365d93a396aa2cd10b5941da4149d8a3f6de5'
prior_pin='32b3ea0d2752c34b06df84f384b7028d0294b2e6'
full='PROJECT CONTROL BOOTSTRAP COMPLETE'
limited='LIMITED ADOPTION COMPLETE'
no='NO ADOPTION'
recover='RECOVERY COMPLETE'
reconcile='RECONCILIATION COMPLETE'
proposal='PROPOSED'
hold='BOOTSTRAP BLOCKED'
rows=dict((label,fields) for label,fields in re.findall(r'^\| [^|]+ \| `([^\x60]+)` \| ([^|]+) \| [^|]+ \|$',guide,re.M))
assert set(rows)=={full,limited,no,recover,reconcile,proposal,hold}
headings=re.findall(r'^\| ([^|]+?) \| [^|]+ \|$',template,re.M)
for f in ('Outcome','Decision, authority and effect','Protocol reference','Formally adopted protocol','Adoption checkpoint',
          'Scope-specific checkpoint','Observed control head','Publication revision and readback','Return and next route'):
    assert f in headings
assert '`NOT ESTABLISHED` for verified absence' in template and '`UNKNOWN` for inaccessible or unverified state' in template

@dataclass(frozen=True)
class Facts:
    route: str
    decision: str
    verified: bool=True
    write_grant: bool=True
    ack: bool=True
    settings: bool=True
    dependent_unknown: bool=False
    original_adopted: str=''
    previous_checkpoint: str=''
    observed_head: str='NOT ESTABLISHED'
    publish_id: str=''
    scope_only: bool=False
    compatible: bool=True
    can_return: bool=True
    material_requested: bool=True

def apply(f):
    """Derive expected return fields; this does not automate the product."""
    pin=f.original_adopted or 'N/A'
    checkpoint=f.previous_checkpoint or 'N/A'
    effect='read-only' if f.can_return else 'held'
    pub='N/A'
    scope_revision='N/A'
    if not f.verified or not f.can_return or (f.material_requested and (not f.ack or not f.settings or f.dependent_unknown)):
        label=hold
        effect='held'
    elif f.decision=='pending':
        label=proposal
    elif f.route=='B' and f.decision=='against':
        label=no
    elif f.route=='C' and f.decision=='recover':
        label=recover
    elif f.route=='B' and f.decision=='limited' and not f.material_requested and f.compatible:
        label=limited
    elif not f.write_grant or not f.publish_id or (f.decision=='limited' and not f.compatible):
        label=hold
        effect='held'
    else:
        pub=f.publish_id
        effect='authorized-control-write'
        if f.decision=='limited':
            label=limited
            scope_revision=pub if f.scope_only else 'N/A'
        elif f.decision=='reconcile':
            label=reconcile
        else:
            label=full
            pin,checkpoint=new_pin,pub
    return label,pin,checkpoint,f.observed_head,pub,scope_revision,effect

a=Facts('A','adopt',publish_id='A-new')
b=Facts('B','adopt',observed_head='B-existing',publish_id='B-full')
c=Facts('C','migrate',original_adopted=prior_pin,previous_checkpoint='C-old-adoption',observed_head='C-live',publish_id='C-migrate')
same=replace(c,decision='recover',publish_id='',original_adopted=new_pin,write_grant=False,material_requested=False,dependent_unknown=True)
no_b=replace(b,decision='against',write_grant=False,publish_id='',material_requested=False)
part=replace(b,decision='limited',scope_only=True,publish_id='B-scope')
cases=[
('A validated initial checkpoint',a,(full,new_pin,'A-new','NOT ESTABLISHED','A-new','N/A','authorized-control-write')),
('B full maps existing process',b,(full,new_pin,'B-full','B-existing','B-full','N/A','authorized-control-write')),
('C effective new pin',c,(full,new_pin,'C-migrate','C-live','C-migrate','N/A','authorized-control-write')),
('B limited reference only, excludes deployment',part,(limited,'N/A','N/A','B-existing','B-scope','B-scope','authorized-control-write')),
('B limited existing scope with no receiving write or scope checkpoint',replace(part,material_requested=False,write_grant=False,publish_id=''),(limited,'N/A','N/A','B-existing','N/A','N/A','read-only')),
('B limited cannot weaken used invariants',replace(part,compatible=False),(hold,'N/A','N/A','B-existing','N/A','N/A','held')),
('B decision against adoption no receiving write',no_b,(no,'N/A','N/A','B-existing','N/A','N/A','read-only')),
('B competent diagnosis records verified absence',replace(no_b,observed_head='NOT ESTABLISHED'),(no,'N/A','N/A','NOT ESTABLISHED','N/A','N/A','read-only')),
('B competent decision with independent adoption evidence, control HEAD unavailable',replace(no_b,observed_head='UNKNOWN'),(no,'N/A','N/A','UNKNOWN','N/A','N/A','read-only')),
('B no adoption without authorized return destination',replace(no_b,can_return=False),(hold,'N/A','N/A','B-existing','N/A','N/A','held')),
('B unavailable state material to classification',replace(no_b,observed_head='UNKNOWN',verified=False),(hold,'N/A','N/A','UNKNOWN','N/A','N/A','held')),
('B undecided without write request',replace(no_b,decision='pending'),(proposal,'N/A','N/A','B-existing','N/A','N/A','read-only')),
('B effect missing grant',replace(b,write_grant=False),(hold,'N/A','N/A','B-existing','N/A','N/A','held')),
('A missing correlated ACK',replace(a,ack=False),(hold,'N/A','N/A','NOT ESTABLISHED','N/A','N/A','held')),
('C same pin read-only, other UNKNOWN persists',same,(recover,new_pin,'C-old-adoption','C-live','N/A','N/A','read-only')),
('C same pin independently authorized reconciliation',replace(same,decision='reconcile',material_requested=True,write_grant=True,dependent_unknown=False,publish_id='C-recon'),(reconcile,new_pin,'C-old-adoption','C-live','C-recon','N/A','authorized-control-write')),
('C requested dependent effect UNKNOWN',replace(c,dependent_unknown=True),(hold,prior_pin,'C-old-adoption','C-live','N/A','N/A','held')),
('C incomplete mandatory verification',replace(c,settings=False),(hold,prior_pin,'C-old-adoption','C-live','N/A','N/A','held')),
]
records=['case\toutcome\treference_pin\tadopted_pin\tadoption_checkpoint\tobserved_head\tpublication\tscope_checkpoint\teffect\treference_protocol_sha256\tadopted_protocol_sha256\tN_A_rationale']
protocol_digest=hashlib.sha256(protocol.encode()).hexdigest()
for label,facts,expect in cases:
    actual=apply(facts)
    assert expect==actual and actual[0] in rows,(label,actual,expect)
    reasons=[]
    if actual[1]=='N/A':
        reasons.append('No full adoption recorded, so adopted pin/digest and adoption checkpoint do not apply')
    if actual[4]=='N/A':
        reasons.append('No authorized receiving-control revision applied for this outcome')
    if actual[5]=='N/A':
        reasons.append('No scope-only checkpoint recorded')
    records.append('\t'.join([label,actual[0],new_pin,*actual[1:],protocol_digest,
                               protocol_digest if actual[1]!='N/A' else 'N/A',' / '.join(reasons)]))
    print('RETURN PASS |',label,'|',actual[0])
(out/'RETURN_CASES.tsv').write_text('\n'.join(records)+'\n')

line=next(x for x in guide.splitlines() if 'case-sensitive strings' in x)
values=re.search(r'case-sensitive strings `([^`]+)` or `([^`]+)`',line).groups()
assert values==('PUBLIC_CLEARED','RESTRICTED')
assert 'authorized private custody and a safe locator' in guide
assert 'Publish restricted material only through that private route' in guide
assert 'If no equivalent can satisfy a mandatory check, stop the affected effect' in guide
assert 'STRUCTURE_VALID_ONLY' in guide and 'AUTHORIZED' in template
assert 'Restricted material MUST use approved private custody with a safe reference.' in protocol
sample=json.loads((p/'templates/TRANSFER_ENVELOPE.md').read_text().split('```json\n')[1].split('```')[0])
class_cases=[('public','PUBLIC_CLEARED',True),('restricted exact','RESTRICTED',True),('lowercase','restricted',False),
             ('wrong enum','INTERNAL',False),('missing',None,False),('null',None,False),('integer',3,False),
             ('boolean',False,False),('array',[],False)]
for label,value,wanted in class_cases:
    envelope=json.loads(json.dumps(sample))
    item=envelope['artifacts'][0]
    if label=='missing':
        item.pop('classification')
    else:
        item['classification']=value
    manual=isinstance(item.get('classification'),str) and item['classification'] in values
    try:
        observed=checker['check'](envelope)=='STRUCTURE_VALID_ONLY'
    except ValueError:
        observed=False
    assert observed==manual==wanted
    print('MANUAL/CHECKER PASS |',label,'| field form',manual)
def deposit_gate(classification,is_authorized_destination,safe_locator,equivalent_check,checker_available):
    if not checker_available and not equivalent_check:
        return 'STOP_UNVERIFIED'
    if not is_authorized_destination or not safe_locator:
        return 'STOP_CUSTODY'
    return 'FORM_ONLY_PRIVATE_ROUTE' if classification=='RESTRICTED' else 'FORM_ONLY'
for label,args,expect in (
    ('authorized private and safe',('RESTRICTED',True,True,True,False),'FORM_ONLY_PRIVATE_ROUTE'),
    ('public destination for restricted',('RESTRICTED',False,True,True,False),'STOP_CUSTODY'),
    ('unsafe locator for restricted',('RESTRICTED',True,False,True,False),'STOP_CUSTODY'),
    ('no tool and no equivalent',('PUBLIC_CLEARED',True,True,False,False),'STOP_UNVERIFIED'),
    ('equivalent structural check',('PUBLIC_CLEARED',True,True,True,False),'FORM_ONLY')):
    assert deposit_gate(*args)==expect
    print('CUSTODY ORACLE PASS |',label,'|',expect)

bare=tmp/'remote.git'
reader=tmp/'fresh-reader'
def git(loc,*args,data=None,expected=0):
    cmd=['git','-c','user.name=Synthetic QA','-c','user.email=fixture@example.invalid','-C',str(loc),*args]
    r=subprocess.run(cmd,input=data,capture_output=True)
    assert r.returncode==expected,(cmd,r.returncode,r.stderr)
    return r
git(tmp,'init','--bare',str(bare))
def g(*args,data=None):
    return git(bare,*args,data=data).stdout
def commit(content,parent=None):
    inputs=[]
    for path,body in sorted(content.items()):
        oid=g('hash-object','-w','--stdin',data=body.encode()).decode().strip()
        inputs.append(f'100644 blob {oid}\t{path}\n')
    tree=g('mktree',data=''.join(inputs).encode()).decode().strip()
    lineage=['-p',parent] if parent else []
    return g('commit-tree',tree,*lineage,'-m','Synthetic QA').decode().strip()
zero='0'*40
def setref(branch,rev,expect):
    if expect!=zero:
        g('merge-base','--is-ancestor',expect,rev)
    g('update-ref',branch,rev,expect)
def ref(name):
    return g('rev-parse',name).decode().strip()
def at(rev,path):
    return g('show',f'{rev}:{path}').decode()
e='refs/heads/evidence'
a_ref='refs/heads/atlas-control'
b_ref='refs/heads/boreal-control'
c_ref='refs/heads/cierzo-control'
ack=commit({'ack.txt':'Synthetic grant and durable correlated ACK, verified before material effect\n'})
setref(e,ack,zero)
assert 'durable correlated ACK' in at(ack,'ack.txt') and not g('for-each-ref',a_ref)
assert apply(replace(a,ack=False))[0]==hold
a1=commit({'pin.txt':new_pin,'grant.txt':'Synthetic A effective adoption\n'})
setref(a_ref,a1,zero)
a2=commit({'pin.txt':new_pin,'route.txt':'Continue audited scope\n'},a1)
attempt=commit({'pin.txt':new_pin,'competing.txt':'Distinct concurrent proposal\n'},a1)
assert attempt not in (a1,a2)
setref(a_ref,a2,a1)
bad=git(bare,'update-ref',a_ref,attempt,a1,expected=128)
assert b'expected' in bad.stderr and ref(a_ref)==a2
print(f'GIT A PASS | ACK {ack}, checkpoint {a1}, winner {a2}, distinct stale candidate {attempt} refused.')

old={'process.md':'Existing process retained.\n','tracker.md':'Open request remains in original process.\n'}
b0=commit(old); setref(b_ref,b0,zero)
b_none=commit({'ack.txt':at(ack,'ack.txt'),'diagnosis.md':f'NO ADOPTION; Owner decided; observed receiving HEAD {b0}; adopted/checkpoint N/A; publication to receiver N/A.'},ack)
setref(e,b_none,ack)
assert ref(b_ref)==b0 and all(at(b0,k)==v for k,v in old.items())
b_partial=commit({**old,'limited.md':f'Ref {new_pin}; no formal pin; scope intake; excludes deployment; invariants and compatibility retained.'},b0)
setref(b_ref,b_partial,b0)
assert all(at(b_partial,k)==v for k,v in old.items())
print(f'GIT B PASS | No-adoption return at evidence {b_none} preserved {b0}; limited scope publication {b_partial} separately retained both records.')

legacy={'pin.txt':new_pin,'frozen.txt':'Frozen scope remains exact.\n','pending.txt':'UNKNOWN. Hold dependent effect.\n','legacy.json':'{"origin":"preserve"}\n'}
c0=commit(legacy); setref(c_ref,c0,zero)
c_live=commit({**legacy,'request.md':'Observe revised HEAD independently of adoption checkpoint.\n'},c0)
setref(c_ref,c_live,c0)
recovered=apply(replace(same,previous_checkpoint=c0,observed_head=c_live))
assert recovered==(recover,new_pin,c0,c_live,'N/A','N/A','read-only') and ref(c_ref)==c_live
c_pub=commit({**legacy,'request.md':at(c_live,'request.md'),'recovery.md':f'Explicit reconciliation: original checkpoint {c0}, observed {c_live}.'},c_live)
setref(c_ref,c_pub,c_live)
assert c0!=c_live!=c_pub and all(at(c_pub,k)==v for k,v in legacy.items())
git(tmp,'init',str(reader))
git(reader,'fetch',str(bare),f'{c_ref}:refs/remotes/fixture/cierzo')
assert git(reader,'show',f'{c_pub}:pending.txt').stdout.decode()==legacy['pending.txt']
assert c0 in git(reader,'show',f'{c_pub}:recovery.md').stdout.decode()
assert not g('for-each-ref','refs/heads/product')
print(f'GIT C PASS | Read-only recovery held {c_live}; authorized reconciliation {c_pub} retained {c0}, pin, legacy and UNKNOWN. Fresh reader recovered predecessor and held effect; product ref absent.')
