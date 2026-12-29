import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
r=Path(__file__).resolve().parent
m=json.loads((r/'orca-plugin.json').read_text(encoding='utf-8'))
out=r/'dist'/ (m['id']+'-'+m['version']+'.zip')
out.parent.mkdir(exist_ok=True)
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for f in [r/'orca-plugin.json',r/'panel.html',r/'README.md',r/'LICENSE']+[p for d in ('assets','icons','themes','terminal') for p in (r/d).rglob('*') if p.is_file()]:
  z.write(f,f.relative_to(r).as_posix())
print(out.name)
