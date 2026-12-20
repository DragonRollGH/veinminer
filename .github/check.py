import sys,io,zipfile,hashlib,re
z=zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
m=z.read('horizon-mod.toml').decode(); w=z.read('mod.wasm')
assert 'gearbox_veinminer' in m and hashlib.sha512(w).hexdigest() in m
s=io.BytesIO(w); assert s.read(8)==b'\0asm\1\0\0\0'
def size():
    n=0
    for shift in range(0,35,7):
        b=s.read(1)[0]; n|=(b&127)<<shift
        if b<128:return n
    raise ValueError()
while True:
    k=s.read(1);assert k
    d=s.read(size())
    if k==b'\2':break
print('sdk:',re.findall('sdk = .*',z.read('Cargo.toml').decode()),'source mentions:',[f for f in z.namelist() if f.endswith('.rs') and b'clipboard_text' in z.read(f)])
assert b'ClientHost::clipboard_text' not in d and b'ClientHost::set_clipboard_text' not in d, 'forbidden clipboard import'
assert len(d)>100
print('PASS',len(d),hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())
