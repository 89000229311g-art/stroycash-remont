"""Apply only the eight pinned public static files, preserving unrelated site changes."""
import base64
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

os.umask(0o077)
bundle=json.load(sys.stdin)
root=Path('/var/www/remont.stroycash.ru')
release=Path('/root/stroycash-remont/.releases/case-pages-20261221')
m=bundle['manifest']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,b,a):
    t=p.with_name('.'+p.name+'.case-pages-stage');assert not t.exists()
    with t.open('xb')as f:f.write(b);f.flush();os.fsync(f.fileno())
    os.chmod(t,a['mode']);os.chown(t,a['uid'],a['gid']);os.replace(t,p)
allowed={'sitemap.xml','portfolio-discovery.html','portfolio-apartments.html','case-mosfilmovskaya.html','case-akademika-pavlova.html','case-discovery-84-green.html','case-discovery-84-light.html','case-discovery-48.html'}
assert set(m['before'])==set(m['after'])==set(bundle['files'])==allowed
with open('/run/lock/sc-remont-static-release.lock','a')as lock:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    assert not release.exists()
    for n,h in m['before'].items():
        p=root/n;assert not p.is_symlink()
        assert (sha(p)if p.exists()else None)==h,n
        content=base64.b64decode(bundle['files'][n],validate=True)
        assert hashlib.sha256(content).hexdigest()==m['after'][n]
    release.mkdir(mode=0o700)
    attrs={}
    for n,h in m['before'].items():
        p=root/n;st=(p if p.exists()else root/'portfolio-discovery.html').stat()
        attrs[n]={'mode':st.st_mode&0o777,'uid':st.st_uid,'gid':st.st_gid}
        if h:
            shutil.copy2(p,release/(n+'.before'));os.chmod(release/(n+'.before'),0o600)
    (release/'manifest.json').write_text(json.dumps(m))
    (release/'attributes.json').write_text(json.dumps(attrs))
    (release/'rollback.py').write_bytes(base64.b64decode(bundle['rollback'],validate=True));os.chmod(release/'rollback.py',0o700)
    changed=[]
    try:
        order=[n for n in allowed if m['before'][n]is None]+['portfolio-discovery.html','portfolio-apartments.html','sitemap.xml']
        for n in order:
            p=root/n;assert (sha(p)if p.exists()else None)==m['before'][n]
            put(p,base64.b64decode(bundle['files'][n],validate=True),attrs[n]);changed.append(n)
        assert all(sha(root/n)==h for n,h in m['after'].items())
    except Exception:
        for n in reversed(changed):
            p=root/n;assert sha(p)==m['after'][n]
            if m['before'][n]:put(p,(release/(n+'.before')).read_bytes(),attrs[n])
            else:p.unlink()
        raise
    result={'installed':True,'github':bundle['github'],'newPages':5,'existingFilesChanged':3,'newImages':0,'serviceRestarted':False,'after':m['after']}
    (release/'receipt.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
