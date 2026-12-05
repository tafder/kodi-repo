# Rebuild addons.xml and addons.xml.md5 from zips/*/addon.xml. Run from the repo root.
import glob, hashlib, re, xml.dom.minidom
parts = []
for p in sorted(glob.glob('zips/*/addon.xml')):
    t = open(p, encoding='utf-8').read()
    parts.append(re.sub(r'^<\?xml[^>]*\?>\s*', '', t).strip())
out = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n' + '\n\n'.join(parts) + '\n</addons>\n'
xml.dom.minidom.parseString(out.encode('utf-8'))
open('addons.xml', 'w', encoding='utf-8', newline='\n').write(out)
open('addons.xml.md5', 'w').write(hashlib.md5(out.encode('utf-8')).hexdigest())
print('addons.xml rebuilt with', len(parts), 'add-ons')
