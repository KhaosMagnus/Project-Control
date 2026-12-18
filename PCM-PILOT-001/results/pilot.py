"""PCM-PILOT-001: local, disposable, synthetic operational rehearsal; no remote writes.
Usage: python3 pilot.py <exact-product-folder> <pinned-v1-protocol-file>
The synthetic identities are not authentication of actual people or agents.
"""
import pathlib as P, subprocess as S, hashlib as H, json, tempfile, sys, copy
src=P.Path(sys.argv[1]).resolve(); old=P.Path(sys.argv[2]).resolve()
pkg=src/'bootstrap/successor'; validator=pkg/'transfer/validate_transfer.py'
pin="29fe93a8783dbf5b0539650fc3cf4fd3765f4320"
tree="8d178111845c062db7fc80412e86c55145db7af0"
oldpin="0c7936bc0e4f5f7aa3fd41c7699acbec3ee1ba8e"
def digest(b): return H.sha256(b).hexdigest()
def git(repo,*args,ok=True):
    r=S.run(["git","-C",str(repo),*args],capture_output=True,text=True)
    if ok and r.returncode: raise RuntimeError((args,r.stdout,r.stderr))
    return r.stdout.strip() if ok else r
def snap(r): return git(r,"show-ref",ok=False).stdout
def write(r,path,data):
    p=r/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data if isinstance(data,bytes) else (data if isinstance(data,str) else json.dumps(data,indent=2,sort_keys=True)+"\n").encode())
def commit(r,msg,branch,expected):
    git(r,"add","--all")
    t=git(r,"write-tree")
    args=["commit-tree",t,"-m",msg]+(["-p",expected] if expected!="0"*40 else [])
    c=git(r,*args)
    git(r,"update-ref",branch,c,expected)
    assert git(r,"rev-parse",branch)==c
    assert git(r,"show","-s","--format=%T",c)==t
    return c
def init(r,existing=False):
    r.mkdir(); git(r,"init","-q","-b","main");git(r,"config","user.email","synthetic@example.invalid");git(r,"config","user.name","Synthetic Fixture")
    if existing:
        write(r,"product.txt","synthetic existing product\n");write(r,"legacy/workflow.txt","existing process preserved\n")
        git(r,"add",".");git(r,"commit","-qm","legacy baseline");return git(r,"rev-parse","HEAD")
def obj(r,rev,path): return git(r,"rev-parse",rev+":"+path)
results={}; events=[]
def passcase(k,e): results[k]={"status":"PASS","evidence":e}
source_before={str(p.relative_to(src)):digest(p.read_bytes()) for p in src.rglob("*") if p.is_file() and ".git" not in p.relative_to(src).parts}
assert len(source_before)==17
for line in (pkg/"MANIFEST.sha256").read_text().splitlines():
    sha,path=line.split(maxsplit=1);assert digest((pkg/path).read_bytes())==sha
assert len((pkg/"MANIFEST.sha256").read_text().splitlines())==15
assert git(src,"write-tree")==tree
pd=digest((pkg/"protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md").read_bytes())
assert H.sha1(b"blob "+str(old.stat().st_size).encode()+b"\0"+old.read_bytes()).hexdigest()=="1ac3689c1e811d1594291afee6b2c1c6efd093d0"
passcase("P01",{"product_pin":pin,"tree":tree,"files":len(source_before),"manifest":15,"protocol_sha256":pd})
with tempfile.TemporaryDirectory(prefix="pcm-pilot-") as tmp:
    root=P.Path(tmp)
    def actor(i,role): return {"project":"SYNTH-PILOT","instance":i,"role":role}
    owner=actor("OWNER","OWNER"); control=actor("PC-001","CONTROL"); dev=actor("DEV-001","AUTHOR"); qa=actor("QA-001","INDEPENDENT_QA")
    def env(t,kind,source,target,assignment,authority,rev,reply=None):
        return {"transfer_id":t,"kind":kind,"reply_to":reply,"source":source,"target":target,"assignment_id":assignment,"authority_ref":authority,"control_revision":rev,"subject":"Synthetic exercise only","artifacts":[],"next_action":"Synthetic bounded next step"}
    def validate(e):
        p=root/"envelope.json";write(root,"envelope.json",e)
        return S.run([sys.executable,str(validator),str(p)],capture_output=True,text=True)
    def gate(e,expected_target,grant,known_rev):
        return e["target"]==expected_target and e["authority_ref"]==grant and e["control_revision"]==known_rev
    def reply(e,prior):
        return e["reply_to"]==prior["transfer_id"] and e["source"]==prior["target"] and e["target"]==prior["source"] and e["assignment_id"]==prior["assignment_id"]
    def checkstruct(e): assert validate(e).stdout.strip()=="STRUCTURE_VALID_ONLY"
    # A: new isolated repository, explicitly absent product baseline and control.
    a=root/"initialize";init(a); assert not snap(a)
    grant="SYNTH-OWNER-GRANT-A"; ass=env("A-T01","ASSIGNMENT",owner,control,"A-001",grant,"VERIFIED_ABSENT")
    checkstruct(ass);assert gate(ass,control,grant,"VERIFIED_ABSENT");events.append("A intake verified")
    ack=env("A-T02","ACK",control,owner,"A-001",grant,"VERIFIED_ABSENT","A-T01");checkstruct(ack);assert reply(ack,ass);write(root,"A-ACK.json",ack); assert json.loads((root/"A-ACK.json").read_text())==ack; events.append("A ACK recorded in synthetic exchange")
    write(a,"decisions/A.json",{"authority":grant,"scope":"local synthetic control initialization only","owner":owner,"authorization":"GRANTED","effective":"revision containing this record","assignment":ass,"ack":ack})
    write(a,"PROJECT_STATE.md",f"Project SYNTH-NEW; Owner synthetic OWNER; grant {grant}; operator PC-001; protocol {pin} sha256 {pd}; product baseline NOT ESTABLISHED (verified empty repo); runs NONE; target/candidate N/A; control refs/heads/meta/project-control; local git CAS; product writes NONE; frozen records append-only; conflicts STOP/Owner; QA and integration separate, no product approval; evidence synthetic only, permanent for exercise archive; missing evidence BLOCKED; recovery read current ref and immutable history; next PROPOSED.\n")
    write(a,"ROLE_REGISTRY.md","OWNER authorization/acceptance; PC-001 control; DEV-001 author; QA-001 independent decision role; INT-001 integration role only upon distinct grant; no role overlap in synthetic fixture.\n")
    write(a,"INSTANCE_REGISTRY.md","PC-001 active on A-001; predecessor N/A; recovery current control ref.\n")
    write(a,"REQUEST_LEDGER.md","A-001 GRANTED synthetic initialization; no product requests.\n")
    write(a,"protocol.md",(pkg/"protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md").read_bytes())
    cp=commit(a,"synthetic initialize","refs/heads/meta/project-control","0"*40);events.append("A conditional publication and readback")
    assert obj(a,cp,"protocol.md")==git(a,"hash-object","protocol.md")
    assert git(a,"rev-parse","refs/heads/main",ok=False).returncode!=0
    report=env("A-T03","REPORT",control,owner,"A-001",grant,cp,"A-T01");checkstruct(report);assert reply(report,ass)
    write(root,"A-return.json",{"entry_route":"A INITIALIZE","outcome":"PROJECT CONTROL BOOTSTRAP COMPLETE","adoption_checkpoint":cp,"observed_head":cp,"publication_revision":cp,"product":"NOT ESTABLISHED","return":report,"boundary":"synthetic abbreviated records; outcome label rehearsed, not full conformance"})
    passcase("P02",{"checkpoint":cp,"events":events.copy(),"return":report,"outcome_label_rehearsed":"PROJECT CONTROL BOOTSTRAP COMPLETE","full_conformance":False,"product_ref_absent":True})
    # B: three outcomes for independently recreated existing fixtures.
    bcases={}
    for scope in ("FULL","LIMITED","NONE"):
        r=root/("adopt-"+scope);base=init(r,True);before=snap(r);oldblob=obj(r,base,"legacy/workflow.txt")
        if scope=="NONE":
            write(root,"B-no-adoption-return.json",{"outcome":"NO ADOPTION","rationale":"synthetic cost exceeds value","decision":"synthetic Owner declines","adopted_pin":"N/A","publication":"N/A","observed":base})
            assert snap(r)==before;assert not git(r,"status","--porcelain")
            bcases[scope]={"outcome":"NO ADOPTION","before":base,"after":base,"write":False};continue
        diagnosis={"existing_product":base,"observed_existing_process":oldblob,"adopted_pin":"NOT ESTABLISHED (fixture inspection)","full":"benefit centralized traceability","limited":"retain legacy process while standardizing intake/ledger","none":"cost outweighs benefit in synthetic scenario"}
        grantb={"diagnosis":diagnosis,"authority":"synthetic Owner","scope":scope,"decision":"GRANTED","reference_pin":pin,"preserve":"legacy process and product ref"}
        write(r,"control/adoption.json",grantb)
        write(r,"control/mapping.json",{"legacy/workflow.txt":oldblob,"product_baseline":base,"scope":scope,"exclusions":"all except intake/ledger" if scope=="LIMITED" else "product changes"})
        if scope=="FULL":write(r,"control/protocol.md",(pkg/"protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md").read_bytes())
        c=commit(r,"synthetic adopt "+scope,"refs/heads/meta/project-control","0"*40)
        assert git(r,"rev-parse","refs/heads/main")==base;assert obj(r,c,"legacy/workflow.txt")==oldblob
        bcases[scope]={"outcome":"PROJECT CONTROL BOOTSTRAP COMPLETE" if scope=="FULL" else "LIMITED ADOPTION COMPLETE","base":base,"publication":c,"adoption_checkpoint":c if scope=="FULL" else "N/A","scope_checkpoint":c if scope=="LIMITED" else "N/A","preserved_product":True,"diagnosis":diagnosis,"outcome_label_only":True}
    passcase("P03",bcases)
    # C: actual pinned historical protocol bytes, synthetic records and manual mapping.
    c=root/"migrate";base=init(c,True);write(c,"control/v1.md",old.read_bytes());write(c,"control/old-transfer.txt","SYNTHETIC V1 ORIGINAL: active A-OLD; no fabricated v1 syntax\n");write(c,"control/pending.json",{"assignment":"A-OLD","effect":"UNKNOWN","dependent":"BLOCKED"});write(c,"control/adoption.json",{"pin":oldpin,"digest":digest(old.read_bytes()),"scope":"synthetic"})
    v1=commit(c,"synthetic historical control","refs/heads/meta/project-control","0"*40)
    original=obj(c,v1,"control/old-transfer.txt");oldobj=obj(c,v1,"control/v1.md")
    write(c,"control/v2.md",(pkg/"protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md").read_bytes());write(c,"control/migration.json",{"old_pin":oldpin,"old_checkpoint":v1,"new_pin":pin,"new_digest":pd,"authority":"synthetic Owner authorized cutover","mapping":{"A-OLD":"preserve and track original","UNKNOWN":"block dependent effect"},"old_transfer_blob":original})
    v2=commit(c,"synthetic migration","refs/heads/meta/project-control",v1)
    assert git(c,"merge-base","--is-ancestor",v1,v2,ok=False).returncode==0
    assert git(c,"rev-parse","refs/heads/main")==base
    assert obj(c,v2,"control/old-transfer.txt")==original and obj(c,v2,"control/v1.md")==oldobj
    assert json.loads((c/"control/pending.json").read_text())["effect"]=="UNKNOWN"
    write(c,"control/observation.json",{"note":"later synthetic observation, not adoption"})
    v3=commit(c,"later observation","refs/heads/meta/project-control",v2);before=snap(c)
    recovery={"outcome":"RECOVERY COMPLETE","adoption_checkpoint":v2,"observed_head":v3,"publication_revision":"N/A","unknown_effect":"BLOCKED"}
    assert snap(c)==before and v2!=v3
    passcase("P04",{"v1_checkpoint":v1,"v2_checkpoint":v2,"recovery":recovery,"original_transfer_blob":original,"historical_protocol_blob":oldobj,"historical_protocol_digest":digest(old.read_bytes()),"product_unchanged":True})
    # Downstream transfer: actual offline structural validator + explicit synthetic policy checks.
    authority="SYNTH-GRANT-ACTION";assignment=env("D-T01","ASSIGNMENT",control,dev,"D-001",authority,v3)
    checkstruct(assignment);assert gate(assignment,dev,authority,v3);seq=["VERIFY"]
    ack=env("D-T02","ACK",dev,control,"D-001",authority,v3,"D-T01");checkstruct(ack);assert reply(ack,assignment);seq.append("ACK")
    write(root,"D-ACK.json",ack);assert (root/"D-ACK.json").exists();write(root,"D-action.txt","synthetic authorized output\n");seq.append("ACTION")
    rep=env("D-T03","REPORT",dev,control,"D-001",authority,v3,"D-T01");rep["artifacts"]=[{"locator":"synthetic-local:D-action.txt","revision":"sha256:"+digest((root/"D-action.txt").read_bytes()),"sha256":digest((root/"D-action.txt").read_bytes()),"bytes":(root/"D-action.txt").stat().st_size,"classification":"PUBLIC_CLEARED"}];checkstruct(rep);assert reply(rep,assignment); artifact=rep["artifacts"][0]; data=(root/"D-action.txt").read_bytes(); assert artifact["sha256"]==digest(data) and artifact["bytes"]==len(data);seq.append("REPORT_VERIFIED")
    qaass=env("D-T04","ASSIGNMENT",control,qa,"Q-001","SYNTH-QA-GRANT",v3,"D-T03");checkstruct(qaass);assert qaass["reply_to"]==rep["transfer_id"] and gate(qaass,qa,"SYNTH-QA-GRANT",v3)
    qaack=env("D-T05","ACK",qa,control,"Q-001","SYNTH-QA-GRANT",v3,"D-T04");checkstruct(qaack);assert reply(qaack,qaass)
    qrep=env("D-T06","REPORT",qa,control,"Q-001","SYNTH-QA-GRANT",v3,"D-T04");qrep["subject"]="Synthetic evaluation: digest and bytes matched; no QA independence claim";checkstruct(qrep);assert reply(qrep,qaass)
    decision=env("D-T07","AUTHORIZATION",owner,control,"I-001","SYNTH-OWNER-SEPARATE-GRANT",v3,"D-T06");decision["subject"]="Synthetic Owner decision: bounded next step; no real integration";checkstruct(decision);seq+=["SEPARATE_QA_ROLE_SIMULATED","SEPARATE_OWNER_DECISION_SIMULATED"]
    passcase("P05",{"sequence":seq,"envelopes":[assignment,ack,rep,qaass,qaack,qrep,decision],"validator":"STRUCTURE_VALID_ONLY","actual_independent_QA":False})
    bad=copy.deepcopy(assignment);bad["target"]=qa;checkstruct(bad);assert not gate(bad,dev,authority,v3)
    missing=copy.deepcopy(assignment);missing["authority_ref"]="";assert validate(missing).returncode!=0
    fake=copy.deepcopy(assignment);fake["authority_ref"]="UNVERIFIED";checkstruct(fake);assert not gate(fake,dev,authority,v3)
    badreply=copy.deepcopy(ack);badreply["assignment_id"]="WRONG";checkstruct(badreply);assert not reply(badreply,assignment)
    stale=git(c,"update-ref","refs/heads/meta/project-control",v1,v2,ok=False);assert stale.returncode!=0 and snap(c)==before
    assert not (root/"unauthorized-effect.txt").exists()
    passcase("P06",{"wrong_target":"STOP despite structurally valid","missing_authority":"INVALID","unverified_authority":"STOP despite structurally valid","wrong_correlation":"STOP","stale_expected_head_exit":stale.returncode,"stderr":stale.stderr.strip(),"ref_unchanged":True})
source_after={str(p.relative_to(src)):digest(p.read_bytes()) for p in src.rglob("*") if p.is_file() and ".git" not in p.relative_to(src).parts}
assert source_before==source_after
assert git(src,"write-tree")==tree
passcase("P07",{"source_unchanged":True,"product_tree":tree,"network_calls_in_harness":0,"remote_readback":"performed separately by coordinator","fixture_cleanup":"temporary directory destroyed"})
print(json.dumps({"assignment":"PCM-PILOT-001","scope":"synthetic rehearsal; abbreviated manual mapping; no independent operational QA or actual adoption","git":S.check_output(["git","--version"],text=True).strip(),"python":sys.version.split()[0],"results":results},indent=2))
