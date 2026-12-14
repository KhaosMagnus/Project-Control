"""Independent synthetic QA oracles; this is not product route automation.

Usage: python3 fixture.py RECEIVED_PRODUCT_ROOT FRESH_FIXTURE_DIRECTORY
Only the named new local directory is written; the product input is read-only.
"""
from dataclasses import dataclass, replace
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

product, work = (Path(p).resolve() for p in sys.argv[1:])
work.mkdir()
package = product/'bootstrap/successor'
guide=(package/'START_HERE.md').read_bytes()
protocol=(package/'protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md').read_bytes()
def sha(data): return hashlib.sha256(data).hexdigest()
target=sha(protocol)
for phrase in (b'### A INITIALIZE',b'### B ADOPT',b'### C MIGRATE',b'not establish that the project has no governance',b'Reuse a sufficient current grant',b'An unresolved effect stays UNKNOWN'):
    assert phrase in guide

@dataclass(frozen=True)
class State:
    # Values are independently observed facts/offline scenario inputs, not guesses.
    existing: bool | None
    current: str | None = None
    observed: bool = True
    asked: str | None = None
    limited_scope: bool = False
    preserves_invariants: bool = True
    authority: str = 'sufficient'
    assigned: bool = True
    ack: bool = True
    mandatory_check: bool = True
    has_equivalent: bool = False
    ambiguous: bool = False
    dependent_unknown: bool = False
    request_write: bool = True

def assess(s):
    if s.existing is None or not s.observed or s.ambiguous:
        return 'DISCOVERY', 'SAFE_READS_ONLY'
    route = 'C' if s.current else 'B' if s.existing else 'A'
    if route=='C' and s.current==target:
        return route,'RECONCILE_KEEP_PIN'
    if not s.request_write:
        return route,'PROPOSE_ONLY'
    if route=='B' and s.asked=='none':
        return route,'RECORD_DECISION_KEEP_PROCESS'
    if route=='B' and s.asked not in {'full','limited'}:
        return route,'PROPOSE_OPTIONS'
    if route=='B' and s.asked=='limited' and (not s.limited_scope or not s.preserves_invariants):
        return route,'HOLD_SCOPE'
    if s.authority!='sufficient':
        return route,'HOLD_AUTHORITY'
    if s.assigned and not s.ack:
        return route,'HOLD_ACK'
    if not s.mandatory_check and not s.has_equivalent:
        return route,'HOLD_CHECK'
    if s.dependent_unknown:
        return route,'HOLD_DEPENDENT_EFFECT'
    return route, {'A':'INIT_GOVERNANCE_ONLY','B':'ADOPT_FULL' if s.asked=='full' else 'ADOPT_LIMITED','C':'MIGRATE_PRESERVE'}[route]

new=State(False)
old=State(True)
migration=State(True,current='fixture-predecessor-immutable-pin')
scenarios=[
 ('A valid existing grant reused', new, ('A','INIT_GOVERNANCE_ONLY')),
 ('A draft before authority', replace(new,authority='missing',request_write=False), ('A','PROPOSE_ONLY')),
 ('A missing authority stops write', replace(new,authority='missing'), ('A','HOLD_AUTHORITY')),
 ('A assigned without ACK', replace(new,ack=False), ('A','HOLD_ACK')),
 ('A conflicting authority', replace(new,authority='contradictory'), ('A','HOLD_AUTHORITY')),
 ('B compare full limited and no adoption', old, ('B','PROPOSE_OPTIONS')),
 ('B full', replace(old,asked='full'), ('B','ADOPT_FULL')),
 ('B limited explicit scope and compatibility', replace(old,asked='limited',limited_scope=True), ('B','ADOPT_LIMITED')),
 ('B no adoption preserves process', replace(old,asked='none'), ('B','RECORD_DECISION_KEEP_PROCESS')),
 ('B limited lacks exclusions', replace(old,asked='limited'), ('B','HOLD_SCOPE')),
 ('B limited weakens invariant', replace(old,asked='limited',limited_scope=True,preserves_invariants=False), ('B','HOLD_SCOPE')),
 ('C different pins with continuity', migration, ('C','MIGRATE_PRESERVE')),
 ('C same pin uses recovery', replace(migration,current=target), ('C','RECONCILE_KEEP_PIN')),
 ('C dependent UNKNOWN remains on hold', replace(migration,dependent_unknown=True), ('C','HOLD_DEPENDENT_EFFECT')),
 ('C independent mapping can be drafted with open effects', replace(migration,dependent_unknown=True,request_write=False), ('C','PROPOSE_ONLY')),
 ('unknown project', State(None), ('DISCOVERY','SAFE_READS_ONLY')),
 ('inaccessible store', replace(old,observed=False), ('DISCOVERY','SAFE_READS_ONLY')),
 ('ambiguous material decision', replace(old,ambiguous=True), ('DISCOVERY','SAFE_READS_ONLY')),
 ('unavailable tool with equivalent check', replace(new,mandatory_check=False,has_equivalent=True), ('A','INIT_GOVERNANCE_ONLY')),
 ('mandatory check lacks equivalent', replace(new,mandatory_check=False), ('A','HOLD_CHECK')),
]
for label, facts, expected in scenarios:
    actual=assess(facts)
    assert actual==expected,(label,actual,expected)
    print('SYNTHETIC ORACLE',label,*actual,sep=' | ')

# Git experiments use conditional updates on a local bare repo only.
bare=work/'governance.git'
reader=work/'fresh-reader'
def git(location,*args,body=None,expected=0):
    bootstrap_path='-c'
    cmd=['git',bootstrap_path,'user.name=Fixture', '-c','user.email=fixture@example.invalid','-C',str(location),*args]
    run=subprocess.run(cmd,input=body,capture_output=True)
    assert run.returncode==expected,(cmd,run.returncode,run.stderr)
    return run
work_path=work
git(work_path,'init','--bare',str(bare))
def out(*args,body=None): return git(bare,*args,body=body).stdout
def text_at(head,name): return out('show',f'{head}:{name}')
def obj(files,parent=None,message='Synthetic governance'):
    rows=[]
    for name,data in sorted(files.items()):
        b=out('hash-object','-w','--stdin',body=data).decode().strip()
        rows.append(f'100644 blob {b}\t{name}\n')
    tree=out('mktree',body=''.join(rows).encode()).decode().strip()
    parents=['-p',parent] if parent else []
    return out('commit-tree',tree,*parents,'-m',message).decode().strip()
def publish(branch,latest,expected):
    if expected.strip('0'):
        out('merge-base','--is-ancestor',expected,latest)
    out('update-ref',branch,latest,expected)
zero='0'*40
refA='refs/heads/atlas-control'
refB='refs/heads/boreal-control'
refC='refs/heads/cierzo-control'
assert not out('for-each-ref')
grant=b'SYNTHETIC Owner allows exact governance preparation and conditional control writes only\n'
auth=obj({'GRANT.md':grant})
publish('refs/heads/evidence',auth,zero)
assert text_at(auth,'GRANT.md')==grant
assert assess(replace(new,ack=False))[1]=='HOLD_ACK' and not out('for-each-ref',refA)
ack=b'ASSIGNMENT NMD-T01 ACK NMD-T02, durable, branch atlas-control\n'
e1=obj({'GRANT.md':grant,'ACK.txt':ack},auth,'Synthetic authenticated intake ACK')
publish('refs/heads/evidence',e1,auth)
assert text_at(e1,'ACK.txt')==ack
a_docs={'PROJECT_STATE.md':f'NOMAD | Owner Fixture | CONTROL BOOT | PRODUCT NOT ESTABLISHED | PROTOCOL {target}\n'.encode(),
        'ROLE_REGISTRY.md':b'Owner Fixture, Coordinator BOOT\n','INSTANCE_REGISTRY.md':b'BOOT, active, synthetic only\n',
        'REQUEST_LEDGER.md':b'NMD-T01 governed only, next Owner review\n','PROTOCOL.md':protocol,
        'ROUTE.md':f'Owner review | ACK {e1}:ACK.txt | INPUT {auth}:GRANT.md\n'.encode()}
assert assess(new)[1]=='INIT_GOVERNANCE_ONLY'
a1=obj(a_docs); publish(refA,a1,zero)
a2=obj({**a_docs,'RECEIPT.md':b'First governance publication, verified\n'},a1)
competing=obj({**a_docs,'OTHER.md':b'Independent proposal with old observed head\n'},a1)
assert a2!=competing and a1!=competing
publish(refA,a2,a1)
out('merge-base','--is-ancestor',a1,competing)
rejected=git(bare,'update-ref',refA,competing,a1,expected=128)
assert b'expected' in rejected.stderr and out('rev-parse',refA).decode().strip()==a2
print(f'GIT A | ACK {e1} before initial {a1}; stale expected {a1}, distinct attempted {competing}, winner {a2}; actual update-ref CAS rejected.')

previous={'EXISTING_PROCESS.md':b'Existing working process, preserve\n','TRACKER.md':b'R-1 open work, preserve\n'}
b0=obj(previous); publish(refB,b0,zero)
assert assess(replace(old,asked='none'))[1]=='RECORD_DECISION_KEEP_PROCESS'
assert out('rev-parse',refB).decode().strip()==b0
ret=obj({'GRANT.md':grant,'ACK.txt':ack,'B_NO_ADOPTION.md':f'Owner disposition recorded at separate evidence path; preserved {b0}\n'.encode()},e1)
publish('refs/heads/evidence',ret,e1)
assert out('rev-parse',refB).decode().strip()==b0 and b'preserved' in text_at(ret,'B_NO_ADOPTION.md')
bfull=obj({**previous,'FULL_ADOPTION.md':b'Full scoped mapping for fixture, no product writes\n'},b0)
blimited=obj({**previous,'LIMITED_ADOPTION.md':b'Scope request intake; excludes deployment; compatible tracker remains; no full conformity\n'},b0)
publish(refB,bfull,b0)
publish('refs/heads/boreal-limited',b0,zero)
publish('refs/heads/boreal-limited',blimited,b0)
assert all(text_at(r,p)==body for r in [bfull,blimited] for p,body in previous.items())
print(f'GIT B | no adoption return at separate {ret} keeps {b0}; full {bfull} and limited {blimited} retain exact tracker/process bytes. Return record is QA diagnostic, not candidate-defined BOOTSTRAP_RETURN.')

frozen={'FROZEN.md':b'Old contract preserved\n','LEGACY_ENVELOPE.json':b'{"legacy":"preserve original bytes"}\n',
        'ACTIVE.md':b'Active assignment retained\n','PENDING.md':b'Effect X UNKNOWN. No dependent writes.\n'}
c0=obj({**frozen,'PIN.txt':b'fixture-predecessor-immutable-pin\n'})
publish(refC,c0,zero)
assert assess(replace(migration,dependent_unknown=True))[1]=='HOLD_DEPENDENT_EFFECT'
assert out('rev-parse',refC).decode().strip()==c0
assert assess(migration)[1]=='MIGRATE_PRESERVE'
c1=obj({**frozen,'PIN.txt':(target+'\n').encode(),'MIGRATION_MAP.md':f'Predecessor {c0}; new protocol {target}; UNKNOWN retained, dependent effect blocked; synthetic authorized independent mapping only\n'.encode(),'ROUTE.md':b'Recover current state, no second migration\n'},c0)
publish(refC,c1,c0)
assert all(text_at(c1,p)==body for p,body in frozen.items())
assert assess(replace(migration,current=target))[1]=='RECONCILE_KEEP_PIN'
assert out('rev-parse',refC).decode().strip()==c1
print(f'GIT C | {c0} -> {c1}; frozen, envelope, active assignment and UNKNOWN matched by bytes; same-pin branch preserved.')

git(work,'init',str(reader))
git(reader,'fetch',str(bare),f'{refA}:refs/remotes/fixture/atlas',f'{refC}:refs/remotes/fixture/cierzo','refs/heads/evidence:refs/remotes/fixture/evidence')
def read_fresh(head,path): return git(reader,'show',f'{head}:{path}').stdout
assert read_fresh(a2,'PROJECT_STATE.md')==a_docs['PROJECT_STATE.md']
assert read_fresh(a2,'ROUTE.md')==a_docs['ROUTE.md'] and sha(read_fresh(a2,'PROTOCOL.md'))==target
assert read_fresh(e1,'ACK.txt')==ack and read_fresh(auth,'GRANT.md')==grant
assert read_fresh(c0,'PIN.txt')==b'fixture-predecessor-immutable-pin\n' and read_fresh(c1,'PENDING.md')==frozen['PENDING.md']
assert not out('for-each-ref','refs/heads/product')
print(f'GIT RECOVERY | fresh reader recovered exact A/C HEADs, role, grant, ACK, protocol digest {target}, predecessor, UNKNOWN and next route; product ref absent.')
