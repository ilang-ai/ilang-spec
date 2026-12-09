# C7 of products/paper-chain/ACCEPTANCE.ilang.md 1.1, run 2026-12-09, with Microsoft Word on the owner's Minisforum.
# Opens paper-sealed-min.docx in Word through COM (pywin32), records the Word version and what Word sees of the
# document's custom XML parts, stores the part in the chain namespace as Word serialises it (word-sees-part.xml),
# saves the document unchanged as paper-sealed-min-after-word.docx (SaveAs2, FileFormat 12 = wdFormatXMLDocument),
# then reads the chain back with the task's own command (c7_min_docx.py read ...) and writes c7_word_result.json.
# Nothing in the document is edited, Inspect Document is not run, nothing is retried: the result is recorded as it is.
#   python -X utf8 c7_word.py
import sys, re, json, hashlib, pathlib, platform, subprocess, zipfile, winreg, datetime, importlib.metadata
import xml.etree.ElementTree as ET
import pythoncom
import win32com.client

HERE = pathlib.Path(__file__).resolve().parent
NS = "https://ilang.ai/ns/chain/"
IN = HERE / "paper-sealed-min.docx"
OUT = HERE / "paper-sealed-min-after-word.docx"
PART = HERE / "word-sees-part.xml"
READBACK = HERE / "c7_readback_after-word.chain.txt"
RESULT = HERE / "c7_word_result.json"
CHAIN = (HERE / "chain.txt").read_bytes()
READ_CMD = ["python", "-X", "utf8", "c7_min_docx.py", "read", OUT.name, READBACK.name]

wdFormatXMLDocument = 12
wdDoNotSaveChanges = 0
wdAlertsNone = 0


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def file_facts(p):
    b = p.read_bytes()
    return {"file": p.name, "bytes": len(b), "sha256": sha256(b), "zip_parts": sorted(zipfile.ZipFile(p).namelist())}


def raw_part_facts(p):
    # the custom XML item parts as bytes in the zip, before any XML parsing: what the word processor actually wrote
    z = zipfile.ZipFile(p)
    out = {}
    for n in sorted(z.namelist()):
        if re.fullmatch(r"customXml/item\d+\.xml", n):
            b = z.read(n)
            decl = b.split(b"?>", 1)[0].decode("utf-8", "replace") + "?>" if b.startswith(b"<?xml") else None
            out[n] = {"bytes": len(b), "sha256": sha256(b), "xml_declaration": decl,
                      "crlf_count": b.count(b"\r\n"), "bare_lf_count": b.count(b"\n") - b.count(b"\r\n")}
    return out


def reg_value(path, name):
    try:
        k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path)
        return winreg.QueryValueEx(k, name)[0]
    except OSError:
        return None


def windows_facts():
    nt = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
    return {"platform": platform.platform(), "version": platform.version(), "edition": platform.win32_edition(),
            "product_name_in_registry": reg_value(nt, "ProductName"), "display_version": reg_value(nt, "DisplayVersion"),
            "current_build": reg_value(nt, "CurrentBuild"), "ubr": reg_value(nt, "UBR")}


def run_word(log):
    pythoncom.CoInitialize()
    word = win32com.client.DispatchEx("Word.Application")
    facts = {}
    try:
        word.Visible = False
        word.DisplayAlerts = wdAlertsNone
        facts["version"] = str(word.Version)
        facts["build"] = str(word.Build)
        facts["click_to_run_version_to_report"] = reg_value(r"SOFTWARE\Microsoft\Office\ClickToRun\Configuration", "VersionToReport")
        log.append("Word.Application Version %s Build %s (Click-to-Run VersionToReport %s)" % (
            facts["version"], facts["build"], facts["click_to_run_version_to_report"]))
        doc = word.Documents.Open(str(IN))
        facts["opened"] = str(doc.FullName)
        facts["compatibility_mode"] = int(doc.CompatibilityMode)
        log.append("opened %s (CompatibilityMode %d)" % (doc.FullName, doc.CompatibilityMode))
        count = int(doc.CustomXMLParts.Count)
        parts, seen = [], None
        for i in range(1, count + 1):
            p = doc.CustomXMLParts.Item(i)
            rec = {"index": i, "namespace_uri": str(p.NamespaceURI), "built_in": bool(p.BuiltIn), "id": str(p.Id)}
            if rec["namespace_uri"] == NS:
                xml = str(p.XML)
                rec["xml_chars"] = len(xml)
                if seen is None:
                    seen = xml
                else:
                    log.append("a second part in %s at index %d: word-sees-part.xml keeps the first" % (NS, i))
            parts.append(rec)
        facts["custom_xml_parts_count"] = count
        facts["custom_xml_parts"] = parts
        log.append("CustomXMLParts.Count %d: %s" % (count, "; ".join(
            "%d %s%s" % (r["index"], r["namespace_uri"], " (built-in)" if r["built_in"] else "") for r in parts)))
        if seen is None:
            log.append("no part in namespace %s: word-sees-part.xml not written" % NS)
        else:
            PART.write_bytes(seen.encode("utf-8"))
            log.append("word-sees-part.xml written: %d chars from CustomXMLPart.XML, stored as UTF-8" % len(seen))
        doc.SaveAs2(str(OUT), wdFormatXMLDocument)
        facts["saved_as"] = str(doc.FullName)
        log.append("SaveAs2 %s FileFormat=%d" % (doc.FullName, wdFormatXMLDocument))
        doc.Close(wdDoNotSaveChanges)
        log.append("Close(%d)" % wdDoNotSaveChanges)
    finally:
        word.Quit()
        log.append("Quit")
        pythoncom.CoUninitialize()
    return facts


def word_sees_facts(log):
    if not PART.exists():
        return {"file": PART.name, "written": False}
    b = PART.read_bytes()
    root = ET.fromstring(b)
    text = (root.text or "").encode("utf-8")
    lf = b.replace(b"\r\n", b"\n")
    f = {"file": PART.name, "written": True, "bytes": len(b), "sha256": sha256(b), "root_tag": root.tag,
         "crlf_count": b.count(b"\r\n"), "bare_lf_count": b.count(b"\n") - b.count(b"\r\n"),
         "lf_normalized": {"bytes": len(lf), "sha256": sha256(lf), "note": "the same bytes with every CRLF replaced by LF"},
         "text_bytes": len(text), "text_sha256": sha256(text), "text_identical_to_chain": text == CHAIN,
         "first_diff_positions": [k for k, (a, c) in enumerate(zip(text, CHAIN)) if a != c][:5]}
    log.append("word-sees-part.xml parsed: root %s, text %d bytes, identical to chain.txt: %s; raw %d bytes with %d CRLF, "
               "LF-normalised %d bytes sha256 %s" % (root.tag, len(text), text == CHAIN, len(b), f["crlf_count"], len(lf), sha256(lf)))
    return f


def readback(log):
    r = subprocess.run(READ_CMD, cwd=str(HERE), capture_output=True, text=True, encoding="utf-8")
    log.append("%s -> exit %d" % (" ".join(READ_CMD), r.returncode))
    try:
        out = json.loads(r.stdout)
    except ValueError:
        out = None
    f = {"command": " ".join(READ_CMD), "returncode": r.returncode, "stderr": r.stderr, "reader_output": out}
    if READBACK.exists():
        rb = READBACK.read_bytes()
        f.update({"readback_file": READBACK.name, "readback_bytes": len(rb), "readback_sha256": sha256(rb),
                  "identical": rb == CHAIN, "sha256_equals_chain": sha256(rb) == sha256(CHAIN),
                  "first_diff_positions": [k for k, (a, c) in enumerate(zip(rb, CHAIN)) if a != c][:5]})
        log.append("readback %d bytes sha256 %s | identical: %s" % (len(rb), sha256(rb), rb == CHAIN))
    else:
        f.update({"readback_file": READBACK.name, "identical": False, "sha256_equals_chain": False})
        log.append("readback file not written")
    return f


if __name__ == "__main__":
    started = utcnow()
    log = []
    before = file_facts(IN)
    log.append("input %s %d bytes sha256 %s" % (before["file"], before["bytes"], before["sha256"]))
    log.append("chain.txt %d bytes sha256 %s" % (len(CHAIN), sha256(CHAIN)))
    word = run_word(log)
    after = file_facts(OUT)
    log.append("output %s %d bytes sha256 %s" % (after["file"], after["bytes"], after["sha256"]))
    before["sha256_after_run"] = sha256(IN.read_bytes())
    log.append("input after the run sha256 %s (unchanged: %s)" % (before["sha256_after_run"], before["sha256_after_run"] == before["sha256"]))
    sees = word_sees_facts(log)
    raw = {"input": raw_part_facts(IN), "output": raw_part_facts(OUT)}
    for side in ("input", "output"):
        for n, f in raw[side].items():
            log.append("raw %s %s: %d bytes sha256 %s, CRLF %d, bare LF %d, declaration %s" % (
                side, n, f["bytes"], f["sha256"], f["crlf_count"], f["bare_lf_count"], f["xml_declaration"]))
    rb = readback(log)
    result = {
        "item": "C7",
        "acceptance": "products/paper-chain/ACCEPTANCE.ilang.md 1.1",
        "word_processor": {"name": "Microsoft Word", "version": word["version"], "build": word["build"],
                           "click_to_run_version_to_report": word["click_to_run_version_to_report"],
                           "compatibility_mode_on_open": word["compatibility_mode"]},
        "windows": windows_facts(),
        "machine": platform.node(),
        "tooling": {"python": platform.python_version(), "pywin32": importlib.metadata.version("pywin32"),
                    "reader": "c7_min_docx.py (standard library: zipfile + xml.etree.ElementTree)"},
        "input": before,
        "output": after,
        "chain": {"file": "chain.txt", "bytes": len(CHAIN), "sha256": sha256(CHAIN)},
        "custom_xml_parts_in_word": {"count": word["custom_xml_parts_count"], "parts": word["custom_xml_parts"]},
        "word_sees": sees,
        "raw_custom_xml_parts": raw,
        "readback_method": "the reader unzips the docx and parses the part with an XML parser; the parser's line-end "
                           "normalisation (XML 1.0 section 2.11, CRLF to LF) is applied before the text is compared with chain.txt",
        "readback": rb,
        "c7": {"identical": rb["identical"], "readback_sha256_equals_chain_sha256": rb["sha256_equals_chain"]},
        "log": log,
        "started_utc": started,
        "finished_utc": utcnow(),
    }
    RESULT.write_bytes((json.dumps(result, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    print(json.dumps(result["c7"]))
