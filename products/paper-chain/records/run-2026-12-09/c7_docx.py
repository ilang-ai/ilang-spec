# C7 of products/paper-chain/ACCEPTANCE.ilang.md 1.1, run 2026-12-09: the chain as the custom XML part
# ai.ilang.chain in a docx; "build" writes it, "read" reads it back from any docx (the one a word processor saved).
import sys, zipfile, uuid, pathlib, hashlib, json, io, re
from xml.sax.saxutils import escape
from lxml import etree
import docx

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
NS = "https://ilang.ai/ns/chain/"
chain = (HERE / "chain.txt").read_bytes()
RNS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
REL_CUSTOMXML = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml"
REL_CUSTOMXMLPROPS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps"
DS = "http://schemas.openxmlformats.org/officeDocument/2006/customXml"


def build(path):
    d = docx.Document()
    d.add_heading("Paper Chain 1.1 acceptance run C7, 2026-12-09", 1)
    d.add_paragraph("This paper carries its chain in the custom XML part ai.ilang.chain.")
    buf = io.BytesIO()
    d.save(buf)
    buf.seek(0)
    zin = zipfile.ZipFile(buf)
    # python-docx's template already ships a customXml/item1.xml; the chain part takes the next free number
    existing = [int(m.group(1)) for n in zin.namelist() for m in [re.fullmatch(r"customXml/item(\d+)\.xml", n)] if m]
    k = max(existing, default=0) + 1
    item_name, props_name, rels_name = f"customXml/item{k}.xml", f"customXml/itemProps{k}.xml", f"customXml/_rels/item{k}.xml.rels"
    item = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<ai.ilang.chain xmlns="%s">%s</ai.ilang.chain>'
            % (NS, escape(chain.decode("utf-8")))).encode("utf-8")
    props = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<ds:datastoreItem ds:itemID="{%s}" xmlns:ds="%s">'
             '<ds:schemaRefs><ds:schemaRef ds:uri="%s"/></ds:schemaRefs></ds:datastoreItem>'
             % (str(uuid.uuid4()).upper(), DS, NS)).encode("utf-8")
    item_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="%s">'
                 '<Relationship Id="rId1" Type="%s" Target="itemProps%d.xml"/></Relationships>' % (RNS, REL_CUSTOMXMLPROPS, k)).encode("utf-8")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for zi in zin.infolist():
            data = zin.read(zi.filename)
            if zi.filename == "[Content_Types].xml":
                root = etree.fromstring(data)
                if not any(e.get("Extension") == "xml" for e in root.findall(f"{{{CT_NS}}}Default")):
                    etree.SubElement(root, f"{{{CT_NS}}}Default", Extension="xml", ContentType="application/xml")
                etree.SubElement(root, f"{{{CT_NS}}}Override", PartName="/" + props_name,
                                 ContentType="application/vnd.openxmlformats-officedocument.customXmlProperties+xml")
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            elif zi.filename == "word/_rels/document.xml.rels":
                root = etree.fromstring(data)
                etree.SubElement(root, f"{{{RNS}}}Relationship", Id="rIdChain1", Type=REL_CUSTOMXML, Target="../" + item_name)
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            zout.writestr(zi, data)
        zout.writestr(item_name, item)
        zout.writestr(props_name, props)
        zout.writestr(rels_name, item_rels)


def read_chain(path):
    z = zipfile.ZipFile(path)
    found = []
    for n in z.namelist():
        if re.fullmatch(r"customXml/item\d+\.xml", n):
            root = etree.fromstring(z.read(n))
            if root.tag == f"{{{NS}}}ai.ilang.chain":
                found.append((n, root.text or ""))
    assert len(found) == 1, f"ai.ilang.chain part found {len(found)} times in {path}; parts: {[n for n in z.namelist() if n.startswith('customXml')]}"
    return found[0][0], found[0][1].encode("utf-8")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "build":
        p = OUT / "paper-sealed.docx"
        build(p)
        n, got = read_chain(p)
        print("built", p.name, len(p.read_bytes()), "bytes sha256", hashlib.sha256(p.read_bytes()).hexdigest())
        print("part", n, "| read back identical:", got == chain)
        assert got == chain
    elif mode == "read":
        p = pathlib.Path(sys.argv[2])
        n, got = read_chain(p)
        diff = [k for k, (a, b) in enumerate(zip(got, chain)) if a != b]
        print(json.dumps({"file": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "part": n,
                          "read_back_bytes": len(got), "chain_bytes": len(chain), "identical": got == chain, "first_diffs": diff[:5],
                          "readback_sha256": hashlib.sha256(got).hexdigest(), "chain_sha256": hashlib.sha256(chain).hexdigest(),
                          "zip_parts": sorted(zipfile.ZipFile(p).namelist())}, indent=1))
        (OUT / ("c7_readback_" + p.stem + ".chain.txt")).write_bytes(got)
