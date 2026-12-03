import pathlib,subprocess,json,re,urllib.request,hashlib,tarfile
D=pathlib.Path.cwd();C=json.loads((D/'cloud-tools.json').read_text());image=C['image'];data=D/'cloud-data';data.mkdir(exist_ok=True)
def get(url,dest,sha=None,md5=None):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'SocialMediaScraper-SlackBuild-verification'}),timeout=60) as r:b=r.read()
 if sha:assert hashlib.sha256(b).hexdigest()==sha,url
 if md5:assert hashlib.md5(b).hexdigest()==md5,url
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);return b
subprocess.run(['docker','pull',image],check=True)
base=subprocess.check_output(['docker','run','--rm','--network','none',image,'sh','-c','cat /etc/slackware-version; ls /var/log/packages'],text=True)
assert 'Slackware 15.0' in base;baseLines=base.splitlines()[1:]
installed={x.rsplit('-',3)[0]:x for x in baseLines};(data/'base-installed.txt').write_text(base)
mirror='https://slackware.osuosl.org/slackware64-15.0/'
main=get(mirror+'slackware64/PACKAGES.TXT',data/'base-PACKAGES.TXT').decode();patch=get(mirror+'patches/PACKAGES.TXT',data/'patch-PACKAGES.TXT').decode()
checks=get(mirror+'CHECKSUMS.md5',data/'CHECKSUMS.md5').decode();known={}
for line in checks.splitlines():
 m=re.match(r'^([0-9a-f]{32})\s+\*?(?:\./)?(.+)$',line)
 if m:known[m[2]]=m[1]
def index(text,prefix):
 out={}
 for block in text.split('PACKAGE NAME:')[1:]:
  name=block.splitlines()[0].strip();loc=re.search(r'PACKAGE LOCATION:\s*(\S+)',block);assert loc
  rel=loc[1].removeprefix('./')+'/'+name
  out[name.removesuffix('.txz').removesuffix('.tgz').rsplit('-',3)[0]]=(name,prefix+rel if not rel.startswith(('patches/','slackware64/')) else rel)
 return out
mainIndex=index(main,'');patchIndex=index(patch,'');names=set(installed)|{'perl','binutils','make','diffutils','gcc','gcc-g++','file','findutils','which','xz','pkgtools'}
chosen=[]
for n in sorted(names):
 if n in patchIndex:fn,rel=patchIndex[n]
 elif n not in installed and n in mainIndex:fn,rel=mainIndex[n]
 else:continue
 assert rel in known,rel
 b=get(mirror+rel,data/'host-packages'/fn,md5=known[rel]);chosen.append({'name':n,'package':fn,'relativeURL':rel,'md5':known[rel],'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'fromPatches':n in patchIndex})
(data/'native-package-plan.json').write_text(json.dumps(chosen,indent=2)+'\n')
(data/'expected-native-packages.txt').write_text(''.join(x['package'].removesuffix('.txz').removesuffix('.tgz')+'\n' for x in chosen))
for x in json.loads((D/'distfiles-plan.json').read_text()):get(x['url'],D/'socialmediascraper-mcp'/x['name'],sha=x['sha256'],md5=x['md5'])
get(C['nodeURL'],D/'cloud/nodejs24-bin/node-v24.22.1-linux-x64.tar.xz',sha=C['nodeSHA256'])
get(C['sboToolsURL'],data/'sbo-maintainer-tools.tar.gz',sha=C['sboToolsSHA256'])
with tarfile.open(D/'socialmediascraper-mcp/socialmediascraper-mcp-0.1.1.tgz') as t:o={m.name.removeprefix('package/'):hashlib.sha256(t.extractfile(m).read()).hexdigest() for m in t.getmembers() if m.isfile()}
assert len(o)==13;(data/'original-hashes.json').write_text(json.dumps(o))
print('SLACKWARE_SOURCE_AND_PATCH_FETCH_OK installedBase='+str(len(installed))+' selectedNativePackages='+str(len(chosen))+' packageBytes='+str(sum(x['bytes'] for x in chosen)))
