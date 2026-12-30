from pathlib import Path
import sys,shutil,tempfile,subprocess,os,secrets,time,urllib.request,urllib.error,json
sys.path.insert(0,'pc')
import nova_rooms as nr
from nova_bot import Bot,pick
from nova_table import Game
from nova_cards import Golf,Flip
from nova_release import parse_import
from nova_apps import AppLibrary
def run():
 for lev in ('Easy','Medium','Hard'):
  t=time.monotonic()
  b=Bot(lev);b.click(52);b.click(36)
  assert b.g.count==2 and b.g.turn
  print(lev,round(time.monotonic()-t,3),b.g.note)
 for lev in ('Medium','Hard'):
  g=Game('chess')
  for k in (53,45,12,28,54,38):g.chess(k)
  assert pick(g,lev)==(3,39)
 a=Golf()
 for i in range(120):
  s=a.state();assert len(s['cells'])==42
  if not s['marks'] and not a.stock:break
  a.click(s['marks'][0] if s['marks'] else 35)
 while a.history:a.click(41)
 assert sum(map(len,a.piles))==35 and len(a.stock)==16
 f=Flip();assert len(f.choices())==4
 while f.choices():f.click(f.choices()[0])
 print('PASS Golf, Undo and Flip')
 with tempfile.TemporaryDirectory() as d:
  root=Path(d)
  for name in ['nova_table','nova_rooms','nova_cards','nova_web','nova_bot']:
   shutil.copy('pc/'+name+'.py',root)
  token=secrets.token_hex(24)
  proc=subprocess.Popen([sys.executable,'-I',str(root/'nova_web.py'),'demo.example.ts.net:8443'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env=dict(os.environ,NOVA_CHESS_SECRET=token))
  try:
   assert proc.stdout.readline().strip()==b'READY'
   try:urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8787/chess-room',data=b'{}'));raise AssertionError()
   except urllib.error.HTTPError as e:assert e.code==403
   import hmac
   who=secrets.token_hex(20)
   auth=hmac.digest(token.encode(),('player:'+who).encode(),'sha256').hex()
   def direct(player,k):
    req=urllib.request.Request('http://127.0.0.1:8787/chess-room',headers={'X-Nova-Room':auth,'X-Nova-Player':player,'Content-Type':'application/json'},data=json.dumps(dict(cell=k)).encode())
    return json.load(urllib.request.urlopen(req))
   assert direct(who,1)['status'].startswith('Waiting')
   try:direct('0'*40,-1);raise AssertionError()
   except urllib.error.HTTPError as e:assert e.code==403
   host=('',token)
   def play(key,k=-1,rev=-1,reset=False):
    return nr.arena(key,dict(game='arena',cell=k,rev=rev,reset=reset),host)
   assert len(play('a')['cells'])==3
   code=play('a',1)['detail'].split()[-1];assert len(code)==6
   assert len(play('b',2)['cells'])==12
   for n in code:play('b',int(n)-1 if n!='0' else 10)
   assert 'Black' in play('b',11)['detail']
   assert play('a')['rev']==0
   assert play('b',12,0)['selected']==-1
   assert play('a',52,0)['selected']==52
   assert play('b')['selected']==-1
   assert play('a',36,1)['cells'][36]=='P'
   assert play('b',12,1)['rev']==2
   assert play('b',12,2)['selected']==12
   assert play('b',28,3)['cells'][28]=='p'
   assert play('a')['cells'][28]=='p'
   play('b',reset=True)
   assert play('a')['status']=='Opponent left'
   play('a',reset=True)
   assert play('a',0)['status'].startswith('Waiting')
   assert play('b',0)['cols']==8
   print('PASS two clients, private, Quick Match, wrong turn, stale moves, leave, unauthenticated rejection')
  finally:proc.stdin.close();proc.wait(6)
  a=AppLibrary(root)
  packs,core,_=parse_import(Path('pc/Nova_TV_System.novaupdate').read_bytes())
  assert len(packs)==3
  for pack in packs:a.upload(pack)
  print('PASS bundled packs:',[p['name'] for p in a.catalog()])
run()
