"""Offline repository checks. No historical inference."""
import calendar
import json
import re
from datetime import date
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
PATHS = dict(source="sources/registry", person="data/people", event="data/events",
             organization="data/organizations", office="data/offices",
             relationship="data/relationships", claim="verification/claims",
             chapter="planning/chapters")
REFS = "subject from to holder organization".split()
ARRAYS = "participants source_ids claim_ids primary_events see_also".split()
CITE = re.compile(r"\[(CLM-[A-Z0-9-]+)@(SRC-[A-Z0-9-]+)#([A-Z0-9]+)\]")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, f"duplicate key {k}")
        obj[k] = v
    return obj


def read(path):
    return json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)


def bounds(value):
    if not value:
        return date.min, date.max
    parts = list(map(int, value.split("-")))
    y, m, d = (parts + [1, 1])[:3]
    first = date(y, m, d)
    if len(parts) == 1:
        return first, date(y, 12, 31)
    if len(parts) == 2:
        return first, date(y, m, calendar.monthrange(y, m)[1])
    return first, first


def interval(start, end, label):
    require(bounds(start)[0] <= bounds(end)[1], f"{label}: reversed dates")


def validate(groups, synthetic=False):
    index, orders, owners, triples = {}, set(), set(), set()
    for kind in PATHS:
        schema = read(ROOT / "schemas" / (kind + ".json"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for row in groups.get(kind, []):
            validator.validate(row)
            uid = row["id"]
            require(uid not in index, f"duplicate ID {uid}")
            require(synthetic or not uid.split("-")[1].startswith("TEST"), uid)
            index[uid] = row
    for uid, r in index.items():
        for field in REFS + ARRAYS:
            for ref in ([r[field]] if field in REFS and field in r else r.get(field, [])):
                require(ref in index and ref != uid, f"{uid}: bad reference {ref}")
        interval(r.get("start"), r.get("end"), uid)
        interval(r.get("birth"), r.get("death"), uid)
        for edu in r.get("education", []):
            interval(edu["start"], edu["end"], uid)
        if uid.startswith(("REL-", "POST-")):
            require(r["start"] or r["end"], f"{uid}: missing period")
            if "from" in r:
                require(r["from"] != r["to"], uid)
            if "holder" in r:
                person, org = index[r["holder"]], index[r["organization"]]
                for t in ("start", "end"):
                    for lo, hi in [(person["birth"], person["death"]), (org["start"], org["end"])]:
                        interval(lo, r[t], uid)
                        interval(r[t], hi, uid)
        if "passages" in r:
            require(len({p["key"] for p in r["passages"]}) == len(r["passages"]), uid)
        if "primary_events" in r:
            pos = r["volume"], r["order"]
            require(pos not in orders and not owners.intersection(r["primary_events"]), uid)
            orders.add(pos)
            owners.update(r["primary_events"])
        if "evidence" not in r:
            continue
        links = r["evidence"] + r["counterevidence"]
        require(set(r["source_ids"]) == {x["source"] for x in links}, uid)
        origins = set()
        for x in links:
            src = index[x["source"]]
            require(src["access"] in ("fulltext_read", "passage_verified") and src["accessed"], uid)
            require(any(p["key"] == x["passage"] for p in src["passages"]), uid)
            triples.add((uid, x["source"], x["passage"]))
            if x in r["evidence"] and src["origin"]:
                origins.add(src["origin"])
        if r["status"] in ("provisionally_supported", "verified"):
            require(r["evidence"], uid)
        if r["status"] == "verified":
            require(r["reviewed_by"] and r["reviewed_by"] != r["author_task"]
                    and r["review_report"] and not r["controversy"]
                    and r["category"] not in ("rumor", "counterfactual")
                    and r["confidence"] != "unknown", uid)
            if not synthetic:
                report = (ROOT / r["review_report"]).resolve()
                require(report.is_relative_to(ROOT / "verification") and report.is_file(), uid)
            require(not r["risks"] or len(origins) >= 2, f"{uid}: independent origins")
    return index, triples


def manuscript(body, chapter, triples):
    require(not re.search(r"TODO|FIXME|TBD|待核|待补|待查|\?\?\?|事实核查中", body, re.I), "marker")
    cites = set(CITE.findall(body))
    require(body.count("[CLM-") == len(CITE.findall(body)), "malformed citation")
    require(cites <= triples and {c[0] for c in cites} == set(chapter["claim_ids"]), "citation")
    require(cites, "no citations")
    notes = re.findall(r"\[\^([^\]]+)\](?!:)", body)
    defs = re.findall(r"^\[\^([^\]]+)\]:", body, re.M)
    require(notes and set(notes) == set(defs) and len(set(defs)) == len(defs), "footnotes")


def main():
    groups = {}
    for kind, folder in PATHS.items():
        groups[kind] = []
        for path in sorted((ROOT / folder).rglob("*.json")):
            rows = read(path)
            require(isinstance(rows, list) and rows, str(path))
            groups[kind].extend(rows)
    index, triples = validate(groups)
    for folder in [ROOT, ROOT / "docs", ROOT / "planning", ROOT / "manuscript",
                   ROOT / "research", ROOT / "verification", ROOT / "sources"]:
        for path in folder.glob("*.md" if folder == ROOT else "**/*.md"):
            body = path.read_text(encoding="utf8")
            for target in re.findall(r"\]\(([^)\s]+)\)", body):
                if not target.startswith(("http:", "https:", "#", "mailto:")):
                    require((path.parent / target.split("#")[0]).exists(), f"{path}: {target}")
            if folder.name == "manuscript":
                require(path.stem in index and path.stem.startswith("CH-"), str(path))
                manuscript(body, index[path.stem], triples)
    for path in (ROOT / ".github/workflows").glob("*.y*ml"):
        require(yaml.safe_load(path.read_text())["jobs"], str(path))
    print(f"OK: {len(PATHS)} schemas, {len(index)} production records")


if __name__ == "__main__":
    main()
