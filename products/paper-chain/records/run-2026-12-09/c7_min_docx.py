# C7 of products/paper-chain/ACCEPTANCE.ilang.md 1.1, run 2026-12-09, standard library only (runs where pip is absent).
# build OUT.docx : a minimal docx (document, rels, content types) carrying the chain as the custom XML part ai.ilang.chain,
#                  then reads it back.  read FILE.docx : reads the part back from any docx, e.g. the one a word processor saved.
import sys, zipfile, uuid, pathlib, hashlib, json, re
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
NS = "https://ilang.ai/ns/chain/"
chain = (HERE / "chain.txt").read_bytes()
RNS = "http://schemas.openxmlformats.org/package/2006/relationships"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'


def build(path):
    ct = H + ('<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="xml" ContentType="application/xml"/>'
              '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
              '<Override PartName="/customXml/itemProps1.xml" ContentType="application/vnd.openxmlformats-officedocument.customXmlProperties+xml"/>'
              '</Types>')
    rels = H + ('<Relationships xmlns="%s"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>' % RNS)
    doc = H + ('<w:document xmlns:w="%s"><w:body>'
               '<w:p><w:r><w:t>Paper Chain 1.1 acceptance run C7, 2026-12-09</w:t></w:r></w:p>'
               '<w:p><w:r><w:t>This paper carries its chain in the custom XML part ai.ilang.chain.</w:t></w:r></w:p>'
               '<w:sectPr/></w:body></w:document>' % W)
    docrels = H + ('<Relationships xmlns="%s"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml" Target="../customXml/item1.xml"/></Relationships>' % RNS)
    item = H + ('<ai.ilang.chain xmlns="%s">%s</ai.ilang.chain>' % (NS, escape(chain.decode("utf-8"))))
    props = H + ('<ds:datastoreItem ds:itemID="{%s}" xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml">'
                 '<ds:schemaRefs><ds:schemaRef ds:uri="%s"/></ds:schemaRefs></ds:datastoreItem>' % (str(uuid.uuid4()).upper(), NS))
    itemrels = H + ('<Relationships xmlns="%s"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps" Target="itemProps1.xml"/></Relationships>' % RNS)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n, s in [("[Content_Types].xml", ct), ("_rels/.rels", rels), ("word/document.xml", doc), ("word/_rels/document.xml.rels", docrels),
                     ("customXml/item1.xml", item), ("customXml/itemProps1.xml", props), ("customXml/_rels/item1.xml.rels", itemrels)]:
            z.writestr(n, s.encode("utf-8"))


def read_chain(path):
    z = zipfile.ZipFile(path)
    found = []
    for n in z.namelist():
        if re.fullmatch(r"customXml/item\d+\.xml", n):
            root = ET.fromstring(z.read(n))
            if root.tag == "{%s}ai.ilang.chain" % NS:
                found.append((n, (root.text or "").encode("utf-8")))
    return found


if __name__ == "__main__":
    p = pathlib.Path(sys.argv[2])
    if sys.argv[1] == "build":
        p.parent.mkdir(parents=True, exist_ok=True)
        build(p)
    f = read_chain(p)
    b = p.read_bytes()
    print(json.dumps({"file": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "parts": sorted(zipfile.ZipFile(p).namelist()),
                      "chain_parts": [n for n, _ in f], "identical": [x == chain for _, x in f],
                      "readback_bytes": [len(x) for _, x in f], "readback_sha256": [hashlib.sha256(x).hexdigest() for _, x in f],
                      "first_diff_positions": [[k for k, (a, c) in enumerate(zip(x, chain)) if a != c][:5] for _, x in f],
                      "chain_bytes": len(chain), "chain_sha256": hashlib.sha256(chain).hexdigest()}, indent=1))
    if len(sys.argv) > 3:
        pathlib.Path(sys.argv[3]).write_bytes(f[0][1] if f else b"")
