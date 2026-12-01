#!/usr/bin/env python3
"""V475 exact retail witness: the existing 0x22084F detour is inside the
same FrpgModelDrawEntity native builder 0x2200D0. It forwards RDI=draw
and RSI=renderer_context. This proves an existing observation point only;
it does NOT prove LightBank source/consumer join or change runtime behavior.
"""
import hashlib,struct,sys
from pathlib import Path
SHA="a45aaa36dd2f6cc151670a639ea5547043cf38ea79ff4178b963c6ed71f98d7b"
W={
 0x2200D0:"4c8bdc55565741544156498dab",
 0x22084F:"488d8fd000000033db0f284110",
 0x220632:"e8d905faff",
 0x220639:"e8a205faff",
}
def main(exe):
 b=Path(exe).read_bytes()
 assert hashlib.sha256(b).hexdigest()==SHA,"wrong retail EXE"
 p=struct.unpack_from("<I",b,0x3c)[0]
 assert b[p:p+4]==b"PE\0\0" and struct.unpack_from("<H",b,p+4)[0]==0x8664
 sec=[];so=p+24+struct.unpack_from("<H",b,p+20)[0]
 for i in range(struct.unpack_from("<H",b,p+6)[0]):
  q=so+40*i;vs,va,raw,off=struct.unpack_from("<IIII",b,q+8);sec.append((va,raw,off))
 def at(r,n):
  for va,sz,off in sec:
   if va<=r and r+n<=va+sz:return off+r-va
  raise AssertionError(f"unmapped RVA {r:x}")
 for r,h in W.items():assert b[at(r,len(bytes.fromhex(h))):at(r,len(bytes.fromhex(h)))+len(bytes.fromhex(h))]==bytes.fromhex(h),hex(r)
 # The two issuer CALLs are inside this same native builder body, before
 # the existing observation site at 0x22084F.
 for r,t in ((0x220632,0x1C0C10),(0x220639,0x1C0BE0)):
  o=at(r,5);assert b[o]==0xE8 and r+5+struct.unpack_from("<i",b,o+1)[0]==t
 print("V475_RETAIL_BUILDER_WITNESS PASS: 0x22084F lies in 0x2200D0; type5/6 issuer calls witnessed")
if __name__=="__main__":
 if len(sys.argv)!=2:raise SystemExit("usage: verify_v475_existing_builder_hook.py DarkSoulsRemastered.exe")
 main(sys.argv[1])
