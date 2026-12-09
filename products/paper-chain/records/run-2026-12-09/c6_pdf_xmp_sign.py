# C6 and C11(a) of products/paper-chain/ACCEPTANCE.ilang.md 1.1, run 2026-12-09.
# Writes the chain into a PDF as the XMP property ai.ilang:chain (namespace https://ilang.ai/ns/chain/),
# reads it back with a second reader (lxml on the raw Metadata stream), signs the PDF with pyHanko,
# validates the signature with the chain inside, then edits one byte of the chain in the signed file twice
# (a structural byte, a free-text byte) and validates again.
import sys, json, hashlib, datetime, pathlib, inspect
import pikepdf
from lxml import etree

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
NS = "https://ilang.ai/ns/chain/"
PREFIX = "ai.ilang"
chain = (HERE / "chain.txt").read_bytes()
assert b"\r" not in chain and chain.endswith(b"\n"), "chain must be UTF-8 with LF"
log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    log.append(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


say("pikepdf", pikepdf.__version__, "| chain bytes", len(chain), "sha256", sha(chain))

# ---- 1. a one-page paper -------------------------------------------------------------------------
pdf = pikepdf.new()
page = pdf.add_blank_page(page_size=(595, 842))
font = pdf.make_indirect(pikepdf.Dictionary(Type=pikepdf.Name.Font, Subtype=pikepdf.Name.Type1, BaseFont=pikepdf.Name.Helvetica))
page.obj["/Resources"] = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font))
body = (b"BT /F1 11 Tf 60 780 Td (Paper Chain 1.1 acceptance run C6, 2026-12-09) Tj "
        b"0 -16 Td (This paper carries its chain in the XMP property ai.ilang:chain.) Tj ET")
page.obj["/Contents"] = pdf.make_stream(body)

# ---- 2. the XMP property ------------------------------------------------------------------------
from pikepdf.models import metadata as pm
reg = getattr(pm, "register_xml_namespace", None) or getattr(pm.PdfMetadata, "register_xml_namespace", None)
say("register_xml_namespace:", reg.__module__ if reg else None, inspect.signature(reg) if reg else "MISSING")
reg(NS, PREFIX)
with pdf.open_metadata(set_pikepdf_as_editor=False, update_docinfo=False) as meta:
    meta[f"{PREFIX}:chain"] = chain.decode("utf-8")
    meta["dc:title"] = "Paper Chain 1.1 acceptance C6"
sealed = OUT / "paper-sealed.pdf"
pdf.save(sealed, compress_streams=False)
say("sealed:", sealed.name, len(sealed.read_bytes()), "bytes, sha256", sha(sealed.read_bytes()))


# ---- 3. read back with a second reader: lxml on the raw Metadata stream --------------------------
def read_chain(path):
    p = pikepdf.open(path)
    md = p.Root.Metadata
    filt = md.get("/Filter")
    raw = md.read_raw_bytes()  # the bytes as they sit in the file
    root = etree.fromstring(raw)
    els = root.findall(f".//{{{NS}}}chain")
    if len(els) == 1:
        val = els[0].text
        form = "element"
    else:
        descs = [d for d in root.iter("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}Description") if f"{{{NS}}}chain" in d.attrib]
        assert len(descs) == 1, f"chain property found {len(els)} times as element, {len(descs)} as attribute"
        val = descs[0].attrib[f"{{{NS}}}chain"]
        form = "attribute"
    prefixes = {v: k for k, v in root.nsmap.items()}
    for el in root.iter():
        prefixes.update({v: k for k, v in el.nsmap.items()})
    return val.encode("utf-8"), {"filter": str(filt) if filt is not None else None, "form": form, "prefix_in_file": prefixes.get(NS), "xmp_bytes": len(raw)}


got, info = read_chain(sealed)
say("read back (lxml):", info, "| identical:", got == chain, "| sha256 read", sha(got))
assert got == chain, "C6 read-back differs"
assert info["filter"] is None, "Metadata stream is compressed; the byte edit of C11 needs it raw"
(OUT / "c6_readback.chain.txt").write_bytes(got)

# ---- 4. sign with pyHanko -----------------------------------------------------------------------
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa

key = rsa.generate_private_key(65537, 2048)
name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Paper Chain acceptance test author"),
                  x509.NameAttribute(NameOID.ORGANIZATION_NAME, "iLang Inc. acceptance run 2026-12-09")])
now = datetime.datetime.now(datetime.timezone.utc)
cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
        .serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=365))
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .add_extension(x509.KeyUsage(digital_signature=True, content_commitment=True, key_cert_sign=True, crl_sign=True,
                                     key_encipherment=False, data_encipherment=False, key_agreement=False,
                                     encipher_only=False, decipher_only=False), critical=True)
        .sign(key, hashes.SHA256()))
key_pem = OUT / "test-author.key.pem"
cert_pem = OUT / "test-author.cert.pem"
key_pem.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
cert_pem.write_bytes(cert.public_bytes(serialization.Encoding.PEM))

import pyhanko
from pyhanko.sign import signers
from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import validate_pdf_signature
from pyhanko.keys import load_cert_from_pemder
from pyhanko_certvalidator import ValidationContext
from importlib.metadata import version as pkgver

say("pyHanko", pkgver("pyHanko"), "| cryptography", pkgver("cryptography"))
signer = signers.SimpleSigner.load(str(key_pem), str(cert_pem))
FIELD = "AuthorSignature"
with open(sealed, "rb") as inf:
    w = IncrementalPdfFileWriter(inf)
    out = signers.sign_pdf(w, signers.PdfSignatureMetadata(field_name=FIELD, md_algorithm="sha256",
                                                              reason="the author signs with the chain inside"), signer=signer)
signed = OUT / "paper-sealed-signed.pdf"
signed.write_bytes(out.getvalue())
say("signed:", signed.name, len(signed.read_bytes()), "bytes, sha256", sha(signed.read_bytes()))

vc = ValidationContext(trust_roots=[load_cert_from_pemder(str(cert_pem))], allow_fetching=False)


def validate(path):
    r = PdfFileReader(open(path, "rb"))
    sigs = r.embedded_signatures
    res = []
    for s in sigs:
        st = validate_pdf_signature(s, vc)
        res.append({"field": s.field_name, "signer_cn": st.signing_cert.subject.native.get("common_name") if st.signing_cert else None,
                    "intact": st.intact, "valid": st.valid, "trusted": st.trusted, "coverage": str(st.coverage),
                    "modification_level": str(st.modification_level), "summary": st.summary()})
    return res


v_signed = validate(signed)
say("signature on the signed file:", json.dumps(v_signed))
got2, info2 = read_chain(signed)
say("chain read back from the signed file:", info2, "| identical:", got2 == chain)
assert got2 == chain and all(x["intact"] and x["valid"] and x["trusted"] for x in v_signed), "C6 failed"
(OUT / "c6_readback_signed.chain.txt").write_bytes(got2)
C6 = {"sealed_sha256": sha(sealed.read_bytes()), "signed_sha256": sha(signed.read_bytes()), "chain_sha256": sha(chain),
      "readback_identical_sealed": got == chain, "readback_identical_signed": got2 == chain, "xmp": info2, "signature": v_signed}

# ---- 5. C11(a): one byte of the chain edited in the signed file ---------------------------------
data = signed.read_bytes()


def tamper(needle: bytes, replacement: bytes, tag: str):
    assert len(needle) == len(replacement) and sum(a != b for a, b in zip(needle, replacement)) == 1
    # pyHanko's signing revision rewrote the XMP packet (attribute form), so the chain sits twice in the file: in the
    # sealed revision and in the signing revision a reader resolves to. The byte is edited in the latter.
    i = data.rfind(needle)
    assert i >= 0, f"needle {needle!r} not in the file"
    say(f"needle {needle!r} occurs {data.count(needle)} times; editing the last (the current Metadata stream)")
    t = data[:i] + replacement + data[i + len(needle):]
    p = OUT / f"paper-tampered-{tag}.pdf"
    p.write_bytes(t)
    v = validate(p)
    c, inf = read_chain(p)
    (OUT / f"c11_tampered_{tag}.chain.txt").write_bytes(c)
    diff = [k for k, (a, b) in enumerate(zip(c, chain)) if a != b]
    say(f"tampered[{tag}] byte offset in file {i + [k for k,(a,b) in enumerate(zip(needle, replacement)) if a!=b][0]}; chain read back differs from the sealed chain at chain byte(s) {diff}; signature: {json.dumps(v)}")
    return {"file": p.name, "sha256": sha(t), "file_offset": i, "chain_diff_bytes": diff, "signature": v}


C11 = {"structural": tamper(b"key:authorship|", b"key:authorshiq|", "structural"),
       "free_text": tamper(b"I wrote every section", b"I wrote evary section", "free-text")}
json.dump({"C6": C6, "C11a": C11, "log": log, "run": now.isoformat()}, open(OUT / "c6_c11a_result.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
say("DONE")
