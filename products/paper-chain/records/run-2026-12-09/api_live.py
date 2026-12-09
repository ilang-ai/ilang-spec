# C9, C11(b), C12 of products/paper-chain/ACCEPTANCE.ilang.md 1.1, and the verifier's view of C11(a), against the
# live first verifier humanizer.solutions. Every response is stored verbatim under out/api/.
import json, sys, pathlib, hashlib, urllib.request, re, datetime

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out" / "api"
OUT.mkdir(parents=True, exist_ok=True)
URL = "https://humanizer.solutions/api/v1/audit"
chain = (HERE / "chain.txt").read_text(encoding="utf-8")
manifest = (HERE / "manifest.txt").read_text(encoding="utf-8")
abstract = (HERE / "c9_abstract.txt").read_text(encoding="utf-8")
assert hashlib.sha256(manifest.encode("utf-8")).hexdigest() in chain, "fixture manifest hash is not the chain's record"


def post(name, body):
    req = urllib.request.Request(URL, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json", "User-Agent": "paper-chain-acceptance/1.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        hdr = {k: v for k, v in r.headers.items() if k.lower() in ("date", "cf-ray", "content-type", "server")}
        status = r.status
        raw = r.read()
    j = json.loads(raw)
    (OUT / f"{name}.json").write_text(json.dumps({"request": body, "status": status, "headers": hdr, "response": j},
                                                 indent=1, ensure_ascii=False), encoding="utf-8")
    return j


results = {}


def check(item, cond, msg):
    results.setdefault(item, []).append({"ok": bool(cond), "check": msg})
    print(("ok   " if cond else "FAIL ") + item + ": " + msg)


_BANNED = re.compile(r"verdict_band|synthetic_signal_index|AI-written|ai_written|written by (an )?AI|probability|\d+(\.\d+)?\s?%|percent AI|likely AI|human-written", re.I)


class BANNED:
    # the report's own ::BOUNDARY line says what it never outputs; that negation is not an output of a probability or a verdict,
    # so it is removed before the scan. Everything else, including the echoed text, is scanned.
    @staticmethod
    def search(s):
        s = re.sub(r"::BOUNDARY\{never:[^}]*\}", "", s)
        return _BANNED.search(s)
marks = lambda r: {i["stated"]: i for i in r["subtraction"]["verifier"]["items"]}
decl = lambda r: {i["stated"]: i for i in r["subtraction"]["declaration"]["items"]}

# ---- C9: an authentic non-native abstract, no chain -------------------------------------------------
r = post("c9_no_chain", {"text": abstract})
check("C9", r["chain"]["present"] is False, "chain.present is false")
check("C9", r["provisional_judge"]["mode"] == "M5", f"the verifier's mode is {r['provisional_judge']['mode']}")
check("C9", "ask the author" in json.dumps(r), "the report tells the reader to ask the author")
check("C9", "declaration:no_chain" in r["ilang_audit_record"], "STATE says no_chain")
check("C9", not BANNED.search(json.dumps(r)), "no probability and no sentence that a person or a passage is AI-written")
check("C9", marks(r)["whether the author wrote with AI"]["mark"] == "unknown", "the AI question is marked unknown, no checker")
print("C9 counts:", {k: r.get(k) for k in ("high_weight_hits", "lexical_hit_total", "sentence_count", "mean_sentence_length", "burstiness_cv")}, "lexicon", r.get("lexicon"))

# ---- C12: the sealed paper, chain and manifest shown --------------------------------------------------
r = post("c12_intact_record_shown", {"text": abstract, "chain": chain, "manifest": manifest})
v = r["subtraction"]["verifier"]["items"]
d = decl(r)
check("C12", all(i["mark"] in ("verified", "inferred", "unknown") and i.get("by") for i in v), f"every one of the {len(v)} verifier items carries a mark and a checker")
check("C12", r["chain"]["present"] and r["chain"]["intact"], "chain present and intact")
check("C12", r["chain"]["declaration_verbatim"] == chain.splitlines()[0], "declaration verbatim")
check("C12", r.get("lexicon", {}).get("version") == "1.0.0", f"lexicon version {r.get('lexicon', {}).get('version')}")
rec = next(k for k in d if k.startswith("record="))
mk = next(k for k in d if k.startswith("M="))
check("C12", d[rec]["difference"] == 0 and d[rec]["held"].startswith("sha256(manifest)="), "record subtracted against the shown manifest: 0")
check("C12", d[mk]["difference"] == 0 and d[mk]["held"].startswith("f_v5(V)="), "M subtracted against f_v5: 0")
check("C12", str(d[next(k for k in d if k.startswith("ai="))]["difference"]).startswith("not computed"), "ai clause: not computed")
check("C12", str(d[next(k for k in d if k.startswith("by="))]["difference"]).startswith("unknown"), "by: unknown, the signature is the checker")
check("C12", d["words"]["difference"] == "none to compute", "words: none to compute")
check("C12", set(k.split("=")[0] for k in d) == {"record", "by", "ai", "words", "M"}, "the declaration is subtracted on nothing else")
check("C12", r["provisional_judge"]["mode"] in ("M1", "M2"), f"the verifier's own mode {r['provisional_judge']['mode']} with an intact chain and the record shown")
check("C12", not BANNED.search(json.dumps(r)), "no probability, no verdict on a person")
r2 = post("c12_no_chain", {"text": abstract})
check("C12", r2["subtraction"]["declaration"]["items"] == [] and r2["subtraction"]["declaration"]["note"].startswith("no chain"), "no chain: an exit, nothing subtracted")
r3 = post("c12_record_not_shown", {"text": abstract, "chain": chain})
check("C12", str(decl(r3)[rec]["difference"]).startswith("unknown: ask the author for the record"), "record not shown: unknown, an exit")
absent = re.sub(r"record:[0-9a-f]{64}", "record:absent", chain)
r4 = post("c12_record_absent", {"text": abstract, "chain": absent})
check("C12", str(decl(r4)["record=absent"]["difference"]).startswith("exit"), "record absent, none shown: an exit")
r5 = post("c12_unparseable", {"text": abstract, "chain": chain.replace("::JUDGE{v5.0}", "::JUDGE{v5.1}"), "manifest": manifest})
check("C12", r5["chain"]["intact"] is False and "declaration:broken" in r5["ilang_audit_record"] and r5["subtraction"]["declaration"]["note"].startswith("chain broken"), "a chain that does not parse: broken, never zero")
check("C12", r5["provisional_judge"]["mode"] == "M5", "broken chain: the verifier's own mode M5")

# ---- C11(b): a record whose manifest does not hash to the record field ---------------------------------
r = post("c11b_record_mismatch", {"text": abstract, "chain": chain, "manifest": manifest + "x"})
prob = [p for p in r["chain"]["problems"] if p.startswith("record does not match")]
two = re.findall(r"[0-9a-f]{64}", prob[0]) if prob else []
check("C11b", bool(prob), "problems says record does not match")
check("C11b", len(two) == 2 and two[0] == hashlib.sha256((manifest + "x").encode("utf-8")).hexdigest() and two[1] in chain, "the two hashes are shown: sha256 of the shown manifest, then the chain's")
check("C11b", bool(two) and ("record=" + two[1]) in r["subtraction"]["declaration"]["nonzero"], "subtraction nonzero on record")
check("C11b", r["provisional_judge"]["mode"] == "M5", "mode M5, ask the author")
print("C11b problem line:", prob)

# ---- C11(a): the chains read back from the tampered signed PDFs, as the verifier sees them ----------------
for tag in ("structural", "free-text"):
    p = HERE / "out" / f"c11_tampered_{tag}.chain.txt"
    if not p.exists():
        print("skip", p.name)
        continue
    r = post(f"c11a_{tag}", {"text": abstract, "chain": p.read_text(encoding="utf-8"), "manifest": manifest})
    sig = marks(r).get("the signature over the chain", {})
    st = re.search(r"declaration:[a-z_0-9]+", r["ilang_audit_record"]).group(0)
    print(f"C11a[{tag}]: intact={r['chain']['intact']} mode={r['provisional_judge']['mode']} {st} problems={r['chain']['problems']} | signature item: {sig.get('mark')} / {sig.get('by')}")
    results.setdefault("C11a", []).append({"tag": tag, "intact": r["chain"]["intact"], "mode": r["provisional_judge"]["mode"], "state": st,
                                            "problems": r["chain"]["problems"], "signature_item": sig})

json.dump({"run": datetime.datetime.now(datetime.timezone.utc).isoformat(), "url": URL, "results": results},
          open(OUT / "summary.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
fails = sum(1 for k, v in results.items() for x in v if x.get("ok") is False)
print("FAILS:", fails)
