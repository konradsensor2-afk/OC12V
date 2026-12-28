from pathlib import Path
import re
d=Path('all/org/konradszewcctvg/oc')
checked=0
for f in d.glob('*.smali'):
 if f.name.startswith('Rdzen'):continue
 for name,method in re.findall(r'Lorg/konradszewcctvg/oc/(Rdzen[\w$]*);->([^\s]+)',f.read_text()):
  target=(d/(name+'.smali')).read_text()
  checked+=1
  assert any(method==l.split()[-1] or method in l.split() for l in target.splitlines() if l.startswith(('.method ','.field '))),(f.name,method)
assert checked>0
print("RDZEN ABI OK",checked)
