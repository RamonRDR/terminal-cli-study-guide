"""Strict M08 catalog and deterministic reference projection; never executes commands."""
import posixpath
import re

CATALOG = "curriculum/command-catalog.json"
CATALOG_SCHEMA = "schemas/command-catalog.schema.json"
LOCALES = ("en", "pt-BR", "es")
ENVIRONMENTS = ("ubuntu-bash", "macos-bash", "macos-zsh", "windows-cmd",
                "windows-powershell-5.1", "windows-powershell-7")
INVENTORY = {
    "m08.command-discovery": ["m08.command-discovery.locate-command","m08.command-discovery.identify-command-kind","m08.command-discovery.list-command-candidates","m08.command-discovery.view-usage","m08.command-discovery.read-help","m08.command-discovery.find-help-topic","m08.command-discovery.inspect-command-version","m08.command-discovery.resolve-alias"],
    "m08.filesystem-navigation": ["m08.filesystem-navigation.current-directory","m08.filesystem-navigation.change-directory","m08.filesystem-navigation.parent-directory","m08.filesystem-navigation.home-directory","m08.filesystem-navigation.list-directory","m08.filesystem-navigation.list-hidden","m08.filesystem-navigation.list-recursive","m08.filesystem-navigation.list-details","m08.filesystem-navigation.absolute-path","m08.filesystem-navigation.join-path","m08.filesystem-navigation.path-exists","m08.filesystem-navigation.directory-stack"],
    "m08.file-management": ["m08.file-management.create-directory","m08.file-management.create-file","m08.file-management.write-file","m08.file-management.append-file","m08.file-management.copy-file","m08.file-management.copy-directory","m08.file-management.move-file","m08.file-management.rename-entry","m08.file-management.remove-file","m08.file-management.remove-empty-directory"],
    "m08.file-search": ["m08.file-search.find-by-name","m08.file-search.find-by-extension","m08.file-search.find-by-type","m08.file-search.find-by-size","m08.file-search.find-by-modification","m08.file-search.inspect-file-size","m08.file-search.inspect-timestamps","m08.file-search.inspect-link-target"],
    "m08.text-processing": ["m08.text-processing.read-text","m08.text-processing.first-lines","m08.text-processing.last-lines","m08.text-processing.match-literal","m08.text-processing.match-pattern","m08.text-processing.count-lines","m08.text-processing.sort-lines","m08.text-processing.unique-lines","m08.text-processing.replace-text","m08.text-processing.select-fields"],
    "m08.streams-pipelines": ["m08.streams-pipelines.write-stdout","m08.streams-pipelines.write-stderr","m08.streams-pipelines.redirect-stdout","m08.streams-pipelines.append-stdout","m08.streams-pipelines.redirect-stderr","m08.streams-pipelines.merge-streams","m08.streams-pipelines.pipe-output","m08.streams-pipelines.provide-stdin"],
    "m08.environment-config": ["m08.environment-config.read-env","m08.environment-config.set-session-env","m08.environment-config.unset-session-env","m08.environment-config.list-env","m08.environment-config.inspect-path","m08.environment-config.prepend-child-path","m08.environment-config.inspect-profile","m08.environment-config.inspect-history"],
    "m08.process-job-control": ["m08.process-job-control.list-processes","m08.process-job-control.inspect-process","m08.process-job-control.start-child","m08.process-job-control.start-background","m08.process-job-control.list-jobs","m08.process-job-control.wait-child","m08.process-job-control.receive-job-output","m08.process-job-control.stop-owned-child"],
    "m08.permissions-identity": ["m08.permissions-identity.current-user","m08.permissions-identity.user-id","m08.permissions-identity.group-memberships","m08.permissions-identity.effective-identity","m08.permissions-identity.inspect-mode","m08.permissions-identity.inspect-owner","m08.permissions-identity.inspect-acl","m08.permissions-identity.inspect-access"],
    "m08.system-resources": ["m08.system-resources.os-version","m08.system-resources.kernel-version","m08.system-resources.architecture","m08.system-resources.hostname","m08.system-resources.cpu-info","m08.system-resources.memory-info","m08.system-resources.disk-space","m08.system-resources.uptime"],
    "m08.network": ["m08.network.local-addresses","m08.network.interface-state","m08.network.local-routes","m08.network.dns-config","m08.network.resolve-local-name","m08.network.loopback-reachability","m08.network.list-listeners","m08.network.check-owned-port"],
    "m08.archive-integrity": ["m08.archive-integrity.create-archive","m08.archive-integrity.list-archive","m08.archive-integrity.extract-archive","m08.archive-integrity.compress-file","m08.archive-integrity.decompress-file","m08.archive-integrity.compute-sha256","m08.archive-integrity.verify-sha256","m08.archive-integrity.compare-bytes"],
    "m08.scripting-control": ["m08.scripting-control.run-fixed-script","m08.scripting-control.read-arguments","m08.scripting-control.inspect-exit-status","m08.scripting-control.conditional-branch","m08.scripting-control.iterate-values","m08.scripting-control.define-function","m08.scripting-control.handle-failure","m08.scripting-control.dry-run-guard"],
    "m08.developer-workflows": ["m08.developer-workflows.inspect-workspace","m08.developer-workflows.discover-runtime","m08.developer-workflows.run-local-app","m08.developer-workflows.inspect-git-status","m08.developer-workflows.inspect-git-diff","m08.developer-workflows.inspect-json","m08.developer-workflows.inspect-csv","m08.developer-workflows.record-reproducibility"],
}

GUIDES = ("README.md", "docs/localized/README.pt-BR.md", "docs/localized/README.es.md")
SUFFIXES = ("", ".pt-BR", ".es")
LANGUAGE_LABELS = ("English", "Português", "Español")
PAGE_LABELS = {
    "en": ("Objective", "Scope", "Operations", "Navigation", "Guide", "Previous", "Next"),
    "pt-BR": ("Objetivo", "Escopo", "Operações", "Navegação", "Guia", "Anterior", "Próximo"),
    "es": ("Objetivo", "Alcance", "Operaciones", "Navegación", "Guía", "Anterior", "Siguiente"),
}
STATUSES = ("documentary", "unverified", "unavailable", "planned-native", "native-verified")
INACTIVE = ("unverified", "unavailable")
GAP_INTENTS = frozenset("m08.archive-integrity." + slug for slug in (
    "create-archive", "extract-archive", "compute-sha256", "verify-sha256"))
BAD_LINE = re.compile(r"[\x00-\x09\x0b-\x1f\x7f-\x9f\u2028\u2029]")
BAD_PROSE = re.compile(r"[\x60\\]|<(?:[A-Za-z/!?])|!?\[[^\]]*\]\(")
OP_HEADING = re.compile(r"### (.+) \((m08\.[a-z0-9-]+\.[a-z0-9-]+)\)")
CELL = re.compile(r"- \*\*([^*]+)\*\* · \x60([^\x60]+)\x60 · \x60([^\x60]+)\x60\..*")
SPEC_ROW = re.compile(r"[0-9]+\. \x60(m08\.[a-z0-9-]+\.[a-z0-9-]+)\x60 · (.+)")
TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9:./-]*")
DEPENDENCY = re.compile(r"[A-Za-z0-9_.-]+")
PROOF_FIELDS = ("runId", "jobId", "commit", "command", "phase", "runtime", "observed", "oracle")


def normalized(text):
    if not isinstance(text, str):
        return None
    text = text.replace("\r\n", "\n")
    return None if BAD_LINE.search(text) else text


def clean_code(value):
    return (isinstance(value, str) and bool(value) and value == value.strip()
            and "\n" not in value and BAD_LINE.search(value) is None
            and "\x60" not in value)


def clean_prose(value, meaningful_prose):
    return clean_code(value) and BAD_PROSE.search(value) is None and meaningful_prose(value)


def reference_inventory_errors(manifest):
    entries = manifest["modules"][8]["entries"]
    expected = [(key, len(ids)) for key, ids in INVENTORY.items()]
    errors = []
    if [(e["id"], e.get("targetOperations")) for e in entries] != expected:
        errors.append("reference category inventory mismatch")
    if len({e["status"] for e in entries}) != 1:
        errors.append("reference category publication must be atomic")
    return errors


def _rel(path, target):
    return posixpath.relpath(target, posixpath.dirname(path))


def _link(path, target, label):
    return f"[{label}]({_rel(path, target)})"


def _code(value):
    return "\x60" + value + "\x60"


def locale_row(entry, locale):
    path = entry["localizedPaths"][locale]
    return " · ".join(_link(path, entry["localizedPaths"][loc], label)
                      for loc, label in zip(LOCALES, LANGUAGE_LABELS))


def navigation_row(entry, locale, neighbors):
    path = entry["localizedPaths"][locale]
    labels = PAGE_LABELS[locale]
    links = [_link(path, GUIDES[LOCALES.index(locale)], labels[4])]
    for other in neighbors:
        label = labels[5] if other["order"] < entry["order"] else labels[6]
        links.append(_link(path, other["localizedPaths"][locale], label))
    return " · ".join(links)


def reference_page_errors(entry, locale, content, neighbors):
    path = entry["localizedPaths"][locale]
    content = normalized(content)
    if content is None or not content.strip():
        return [path + ": reference invalid physical lines or empty content"]
    lines = content.split("\n")
    labels = PAGE_LABELS[locale]
    errors = []
    if lines[:4] != ["# " + entry["titles"][locale], "", locale_row(entry, locale), ""]:
        errors.append(path + ": reference title or locale navigation mismatch")
    if [line for line in lines if line.startswith("## ")] != ["## " + x for x in labels[:4]]:
        errors.append(path + ": reference section order mismatch")
    else:
        start = lines.index("## " + labels[0])
        end = lines.index("## " + labels[1])
        if lines[start + 1:end] != ["", *entry["objectives"][locale], ""]:
            errors.append(path + ": reference objective mismatch")
    if lines[-4:] != ["## " + labels[3], "", navigation_row(entry, locale, neighbors), ""]:
        errors.append(path + ": reference navigation mismatch")
    headings = [(i, OP_HEADING.fullmatch(line)) for i, line in enumerate(lines)
                if line.startswith("### ")]
    ids = INVENTORY.get(entry["id"], [])
    if any(match is None for _, match in headings) or [match[2] for _, match in headings if match] != ids:
        errors.append(path + ": reference operation IDs or order mismatch")
    else:
        for k, (index, match) in enumerate(headings):
            stop = headings[k + 1][0] if k + 1 < len(headings) else len(lines)
            cells = [CELL.fullmatch(line) for line in lines[index + 1:stop]
                     if line.startswith("- **")]
            expected = [(env, match[2] + "." + env) for env in ENVIRONMENTS]
            if (any(cell is None for cell in cells)
                    or [(cell[1], cell[2]) for cell in cells if cell] != expected
                    or any(cell and cell[3] not in STATUSES for cell in cells)):
                errors.append(path + ": reference variant IDs or order mismatch " + match[2])
    return errors


def render_reference(catalog, manifest, entry, locale):
    """Pure rendering of controlled Markdown; no Markdown/JSON execution."""
    labels = catalog["labels"][locale]
    index = LOCALES.index(locale)
    path = entry["localizedPaths"][locale]
    cats = manifest["modules"][8]["entries"]
    ci = next(i for i, item in enumerate(cats) if item["id"] == entry["id"])
    records = [o for o in catalog["records"] if o["categoryId"] == entry["id"]]
    by_id = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    sources = list(dict.fromkeys(s for o in records for s in o["sourceIds"]))
    related = " · ".join(_link(path, by_id[s]["localizedPaths"][locale],
                                by_id[s]["titles"][locale]) for s in sources)
    lines = ["# " + entry["titles"][locale], "", locale_row(entry, locale), "",
             "## " + labels["objective"], "", *entry["objectives"][locale], "",
             "## " + labels["context"], "", labels["intro"], "",
             labels["source"] + ": " + related, "",
             _link(path, CATALOG, labels["catalog"]) + " · " +
             _link(path, "docs/specs/command-reference/README" + SUFFIXES[index] + ".md",
                   labels["spec"]), "", "## " + labels["operations"], ""]
    for o in records:
        lines.extend(["### " + o["title"][locale] + " (" + o["intentId"] + ")", "",
                      o["intent"][locale], "", labels["details"] + ": " + o["explanation"][locale], "",
                      labels["fixture"] + ": " + o["fixture"][locale], "",
                      labels["effect"] + ": " + o["effect"][locale], "",
                      labels["safety"] + ": " + o["caution"][locale], ""])
        for v in o["variants"]:
            lines.append("- **" + v["environmentId"] + "** · " + _code(v["variantId"])
                         + " · " + _code(v["status"]) + ". " + catalog["statusDescriptions"][v["status"]][locale])
            if v["syntax"]:
                optional = " · " + labels["optional"] if v["dependencyMode"] == "optional" else ""
                lines.extend(["  - " + labels["syntax"] + ": " + _code(v["syntax"]),
                              "  - " + labels["params"] + ": " + _code(v["parameters"]),
                              "  - " + labels["deps"] + ": " + ", ".join(map(_code, v["dependencies"]))
                              + " · " + _code(v["dependencyMode"]) + optional,
                              "  - " + labels["input"] + ": " + _code(v["inputType"])
                              + " · " + labels["output"] + ": " + _code(v["outputType"]),
                              "  - " + labels["status"] + ": " + catalog["outcomeDescriptions"][v["statusSemantics"]][locale]])
            else:
                lines.append("  - " + labels["syntax"] + ": " + labels["none"])
            evidence = v["evidence"]
            lines.append("  - " + labels["evidence"] + ": " + " · ".join(
                _code(evidence[k]) for k in ("kind", "sourceId", "scope")))
            if evidence["kind"] == "native":
                lines.extend("  - " + k + ": " + _code(evidence[k]) for k in PROOF_FIELDS)
        lines.append("")
    neighbors = [e for e in cats[max(0, ci - 1):ci + 2] if e["id"] != entry["id"]
                 and e["status"] == "published"]
    lines.extend(["## " + labels["nav"], "", navigation_row(entry, locale, neighbors), ""])
    return "\n".join(lines)


def variant_errors(record, variant, environment):
    prefix = record["intentId"] + "." + environment + ": catalog "
    v = variant
    errors = []
    if v["variantId"] != record["intentId"] + "." + environment or v["environmentId"] != environment:
        errors.append(prefix + "variant ID or environment mismatch")
    if v["status"] != v["rationale"] or v["sideEffects"] != record["effectCode"]:
        errors.append(prefix + "classification or effect mismatch")
    if v["status"] == "planned-native" and record["intentId"] not in GAP_INTENTS:
        errors.append(prefix + "unapproved native planning scope")
    if v["status"] in INACTIVE:
        if (v["syntax"] or v["example"] or v["parameters"] or v["dependencies"]
                or v["dependencyMode"] != "none" or v["statusSemantics"] != "unknown"
                or v["inputType"] != "none" or v["outputType"] != "none"):
            errors.append(prefix + "inactive variant contains execution claim")
    else:
        if not clean_code(v["syntax"]) or v["syntax"] != v["example"]:
            errors.append(prefix + "syntax/example mismatch")
        params = v["syntax"].partition(" ")[2] or "(none)"
        if not clean_code(v["parameters"]) or v["parameters"] != params:
            errors.append(prefix + "fixed operands mismatch")
        if (not v["dependencies"] or any(not DEPENDENCY.fullmatch(x) for x in v["dependencies"])
                or v["dependencyMode"] == "none" or v["statusSemantics"] == "unknown"
                or (v["dependencyMode"] == "shell" and v["dependencies"] != ["builtin"])
                or not TOKEN.fullmatch(v["inputType"]) or not TOKEN.fullmatch(v["outputType"])):
            errors.append(prefix + "dependency or IO contract mismatch")
    proof = v["evidence"]
    if v["status"] == "native-verified":
        if (set(proof) != {"kind", "sourceId", "scope", *PROOF_FIELDS}
                or proof["kind"] != "native" or proof["scope"] != "exact-native"
                or proof["sourceId"] not in [record["categoryId"], *record["sourceIds"]]
                or any(not clean_code(proof.get(k)) for k in PROOF_FIELDS)
                or proof.get("command") != v["syntax"]):
            errors.append(prefix + "native evidence metadata incomplete or inconsistent")
    elif (set(proof) != {"kind", "sourceId", "scope"} or proof["kind"] != "none"
          or proof["scope"] != "lookup-only" or proof["sourceId"] not in record["sourceIds"]):
        errors.append(prefix + "non-native variant claims evidence")
    return errors


def validate_catalog(catalog, schema, manifest, tracked_paths, contents, schema_errors, meaningful_prose):
    """Structural proof only: actual CI provenance and semantic translation need review."""
    errors = schema_errors(catalog, schema, "catalog")
    if errors:
        return errors
    errors.extend(reference_inventory_errors(manifest))
    if catalog["schemaVersion"] != "1.0.0" or catalog["environments"] != list(ENVIRONMENTS):
        errors.append("catalog version or environment contract mismatch")
    expected = [(cat, op, i) for cat, ids in INVENTORY.items() for i, op in enumerate(ids, 1)]
    actual = [(o["categoryId"], o["intentId"], o["order"]) for o in catalog["records"]]
    if actual != expected:
        errors.append("catalog approved intent IDs, order or allocation mismatch")
    tracked = set(tracked_paths)
    cats = manifest["modules"][8]["entries"]
    expected_paths = {p for e in cats for p in e["localizedPaths"].values()}
    if {p for p in tracked if p.casefold().startswith("command-reference/")} != expected_paths:
        errors.append("catalog missing or unexpected reference path")
    for path in (CATALOG, CATALOG_SCHEMA):
        if {p for p in tracked if p.casefold() == path.casefold()} != {path}:
            errors.append("catalog missing or colliding tracked path: " + path)
    by_id = {e["id"]: e for m in manifest["modules"] for e in m["entries"]}
    sources = {e["id"] for m in manifest["modules"][:8] for e in m["entries"] if e["status"] == "published"}
    for loc, suffix in zip(LOCALES, SUFFIXES):
        path = "docs/specs/command-reference/README" + suffix + ".md"
        spec = normalized(contents.get(path))
        approved = [SPEC_ROW.fullmatch(line) for line in spec.split("\n")] if spec is not None else []
        approved = [(match[1], match[2]) for match in approved if match]
        if (path not in tracked or approved != [(o["intentId"], o["title"][loc]) for o in catalog["records"]]):
            errors.append("catalog approved title or intent parity mismatch: " + loc)
        label = catalog["labels"][loc]
        if tuple(label[k] for k in ("objective", "context", "operations", "nav", "guide", "previous", "next")) != PAGE_LABELS[loc]:
            errors.append("catalog controlled heading label mismatch: " + loc)
        if any(not clean_prose(v, meaningful_prose) for v in label.values()):
            errors.append("catalog invisible or unsafe label: " + loc)
        for dictionary in ("statusDescriptions", "outcomeDescriptions"):
            if any(not clean_prose(value[loc], meaningful_prose) for value in catalog[dictionary].values()):
                errors.append("catalog invisible or unsafe classification text: " + loc)
    for record in catalog["records"]:
        for field in ("title", "intent", "explanation", "effect", "caution", "fixture"):
            if any(not clean_prose(record[field][loc], meaningful_prose) for loc in LOCALES):
                errors.append("catalog invisible or unsafe localized field: " + record["intentId"] + "." + field)
        if not set(record["sourceIds"]) <= sources:
            errors.append("catalog unknown or unpublished evidence lookup: " + record["intentId"])
        elif any(p not in tracked for s in record["sourceIds"] for p in by_id[s]["localizedPaths"].values()):
            errors.append("catalog untracked source: " + record["intentId"])
        for environment, variant in zip(ENVIRONMENTS, record["variants"]):
            errors.extend(variant_errors(record, variant, environment))
    if errors:
        return errors
    for entry in cats:
        if entry["status"] != "published":
            errors.append("catalog reference category not published: " + entry["id"])
            continue
        for locale in LOCALES:
            path = entry["localizedPaths"][locale]
            if GUIDES[LOCALES.index(locale)] not in tracked:
                errors.append("catalog untracked guide: " + locale)
            if normalized(contents.get(path)) != render_reference(catalog, manifest, entry, locale):
                errors.append("catalog Markdown projection mismatch: " + path)
    return errors


EVIDENCE_MAP = "docs/specs/command-reference/evidence-map.json"
FMA_SOURCE = {
    "runId": "48083642831",
    "commit": "07bdf124fccf4b2ee57e3ff5283ac429d3871071",
    "checkout": "9709eb97f79f80a4f65af09cd0608b2dc89e7e2c",
    "harnessBlob": "f657c29d469117bdb7024d25fe05cbe2f455a84d",
}
FMA_JOBS = dict(zip(ENVIRONMENTS, (
    "147538104605", "147538103882", "147538103882",
    "147538104732", "147538104732", "147538104732")))
FMA_LABELS = dict(zip(ENVIRONMENTS, (
    "Bash", "Bash", "Zsh", "CMD", "Windows PowerShell", "PowerShell 7")))


# R4: immutable C01 literal observations, separate from historical A2 wrappers.
FMA_LITERAL_SOURCE = {
    "runId": "48214033410",
    "attempt": 1,
    "jobId": "147997171479",
    "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
    "checkout": "da8a5ec92329b97843f06c13a7468bad3c24102a",
    "harnessBlob": "4b2417955a51809bb14a91ec961cb35826f8b934",
    "harnessPath": "scripts/m08_exact_ps.py",
    "sourceCatalogBlob": "646853e07e419ad02ced6e62d9fe671b09f009c6",
    "verificationComment": "7571400462",
    "summaryLine": 643,
    "testLine": 644
}
FMA_LITERAL_PROOFS = {
    "m08.archive-integrity.compute-sha256.windows-powershell-5.1": {
        "adjudication": {
            "runId": "48214033410",
            "attempt": 1,
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "checkout": "da8a5ec92329b97843f06c13a7468bad3c24102a",
            "harnessBlob": "4b2417955a51809bb14a91ec961cb35826f8b934",
            "harnessPath": "scripts/m08_exact_ps.py",
            "sourceCatalogBlob": "646853e07e419ad02ced6e62d9fe671b09f009c6",
            "verificationComment": "7571400462",
            "summaryLine": 643,
            "testLine": 644,
            "group": "A2",
            "catalogCommand": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "actualInvocation": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "runtime": "Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo",
            "fixture": "Private note.txt contains exact ASCII abc or abd (3 bytes, no newline).",
            "cases": [
                {
                    "fixture": "abc",
                    "logLine": 639,
                    "scriptSha256": "39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.String",
                    "observed": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
                    "record": "M08-EXACT label=Windows PowerShell fixture=abc runtime=5.1.26100.33822 utility=3.1.0.0 command=FunctionInfo resolution=unique status=0 script-sha256=39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9 digest-type=System.String digest=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad verify-type=System.Boolean verify=True source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                },
                {
                    "fixture": "abd",
                    "logLine": 640,
                    "scriptSha256": "39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.String",
                    "observed": "a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9",
                    "record": "M08-EXACT label=Windows PowerShell fixture=abd runtime=5.1.26100.33822 utility=3.1.0.0 command=FunctionInfo resolution=unique status=0 script-sha256=39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9 digest-type=System.String digest=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 verify-type=System.Boolean verify=False source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                }
            ],
            "commandProvenance": "Unique unqualified FunctionInfo bound to trusted Utility manifest 3.1.0.0 and GUID 1da87e53-152b-403e-98dc-74d7b4d63d59; export bound to trusted nested Script 0.0 and zero GUID; same ScriptBlock reference, file and AST; three resolution checks.",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.",
            "scope": "Two fixed literal evaluations per child, four children total across Desktop/Core; supplemental evidence only, no additional mandatory M08 slots or invocations. Historical A2 missing-file and wrapper evidence retained separately.",
            "decision": "VERIFIED"
        },
        "proof": {
            "kind": "native",
            "sourceId": "m08.archive-integrity",
            "scope": "exact-native",
            "runId": "48214033410",
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "command": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "phase": "literal abc, literal abd",
            "runtime": "Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo",
            "observed": "abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 639); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation."
        }
    },
    "m08.archive-integrity.compute-sha256.windows-powershell-7": {
        "adjudication": {
            "runId": "48214033410",
            "attempt": 1,
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "checkout": "da8a5ec92329b97843f06c13a7468bad3c24102a",
            "harnessBlob": "4b2417955a51809bb14a91ec961cb35826f8b934",
            "harnessPath": "scripts/m08_exact_ps.py",
            "sourceCatalogBlob": "646853e07e419ad02ced6e62d9fe671b09f009c6",
            "verificationComment": "7571400462",
            "summaryLine": 643,
            "testLine": 644,
            "group": "A2",
            "catalogCommand": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "actualInvocation": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "runtime": "Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo",
            "fixture": "Private note.txt contains exact ASCII abc or abd (3 bytes, no newline).",
            "cases": [
                {
                    "fixture": "abc",
                    "logLine": 641,
                    "scriptSha256": "bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.String",
                    "observed": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
                    "record": "M08-EXACT label=PowerShell 7 fixture=abc runtime=7.6.10 utility=7.0.0.0 command=CmdletInfo resolution=unique status=0 script-sha256=bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30 digest-type=System.String digest=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad verify-type=System.Boolean verify=True source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                },
                {
                    "fixture": "abd",
                    "logLine": 642,
                    "scriptSha256": "bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.String",
                    "observed": "a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9",
                    "record": "M08-EXACT label=PowerShell 7 fixture=abd runtime=7.6.10 utility=7.0.0.0 command=CmdletInfo resolution=unique status=0 script-sha256=bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30 digest-type=System.String digest=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 verify-type=System.Boolean verify=False source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                }
            ],
            "commandProvenance": "Unique unqualified CmdletInfo bound to trusted Utility manifest and exported command, same ImplementingType and validated assembly origin; three resolution checks.",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.",
            "scope": "Two fixed literal evaluations per child, four children total across Desktop/Core; supplemental evidence only, no additional mandatory M08 slots or invocations. Historical A2 missing-file and wrapper evidence retained separately.",
            "decision": "VERIFIED"
        },
        "proof": {
            "kind": "native",
            "sourceId": "m08.archive-integrity",
            "scope": "exact-native",
            "runId": "48214033410",
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "command": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash",
            "phase": "literal abc, literal abd",
            "runtime": "Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo",
            "observed": "abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 641); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation."
        }
    },
    "m08.archive-integrity.verify-sha256.windows-powershell-5.1": {
        "adjudication": {
            "runId": "48214033410",
            "attempt": 1,
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "checkout": "da8a5ec92329b97843f06c13a7468bad3c24102a",
            "harnessBlob": "4b2417955a51809bb14a91ec961cb35826f8b934",
            "harnessPath": "scripts/m08_exact_ps.py",
            "sourceCatalogBlob": "646853e07e419ad02ced6e62d9fe671b09f009c6",
            "verificationComment": "7571400462",
            "summaryLine": 643,
            "testLine": 644,
            "group": "A2",
            "catalogCommand": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "actualInvocation": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "runtime": "Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo",
            "fixture": "Private note.txt contains exact ASCII abc or abd (3 bytes, no newline).",
            "cases": [
                {
                    "fixture": "abc",
                    "logLine": 639,
                    "scriptSha256": "39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.Boolean",
                    "observed": "True",
                    "record": "M08-EXACT label=Windows PowerShell fixture=abc runtime=5.1.26100.33822 utility=3.1.0.0 command=FunctionInfo resolution=unique status=0 script-sha256=39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9 digest-type=System.String digest=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad verify-type=System.Boolean verify=True source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                },
                {
                    "fixture": "abd",
                    "logLine": 640,
                    "scriptSha256": "39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.Boolean",
                    "observed": "False",
                    "record": "M08-EXACT label=Windows PowerShell fixture=abd runtime=5.1.26100.33822 utility=3.1.0.0 command=FunctionInfo resolution=unique status=0 script-sha256=39f3161467fec8978ec5a65ae91964aab5fe3fd4b73b520b21e1e51d074e65e9 digest-type=System.String digest=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 verify-type=System.Boolean verify=False source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                }
            ],
            "commandProvenance": "Unique unqualified FunctionInfo bound to trusted Utility manifest 3.1.0.0 and GUID 1da87e53-152b-403e-98dc-74d7b4d63d59; export bound to trusted nested Script 0.0 and zero GUID; same ScriptBlock reference, file and AST; three resolution checks.",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.",
            "scope": "Two fixed literal evaluations per child, four children total across Desktop/Core; supplemental evidence only, no additional mandatory M08 slots or invocations. Historical A2 missing-file and wrapper evidence retained separately.",
            "decision": "VERIFIED"
        },
        "proof": {
            "kind": "native",
            "sourceId": "m08.archive-integrity",
            "scope": "exact-native",
            "runId": "48214033410",
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "command": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "phase": "literal abc, literal abd",
            "runtime": "Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo",
            "observed": "abc=True (System.Boolean, status 0, log line 639); abd=False (System.Boolean, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation."
        }
    },
    "m08.archive-integrity.verify-sha256.windows-powershell-7": {
        "adjudication": {
            "runId": "48214033410",
            "attempt": 1,
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "checkout": "da8a5ec92329b97843f06c13a7468bad3c24102a",
            "harnessBlob": "4b2417955a51809bb14a91ec961cb35826f8b934",
            "harnessPath": "scripts/m08_exact_ps.py",
            "sourceCatalogBlob": "646853e07e419ad02ced6e62d9fe671b09f009c6",
            "verificationComment": "7571400462",
            "summaryLine": 643,
            "testLine": 644,
            "group": "A2",
            "catalogCommand": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "actualInvocation": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "runtime": "Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo",
            "fixture": "Private note.txt contains exact ASCII abc or abd (3 bytes, no newline).",
            "cases": [
                {
                    "fixture": "abc",
                    "logLine": 641,
                    "scriptSha256": "bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.Boolean",
                    "observed": "True",
                    "record": "M08-EXACT label=PowerShell 7 fixture=abc runtime=7.6.10 utility=7.0.0.0 command=CmdletInfo resolution=unique status=0 script-sha256=bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30 digest-type=System.String digest=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad verify-type=System.Boolean verify=True source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                },
                {
                    "fixture": "abd",
                    "logLine": 642,
                    "scriptSha256": "bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30",
                    "status": 0,
                    "stderr": "empty (strict oracle)",
                    "type": "System.Boolean",
                    "observed": "False",
                    "record": "M08-EXACT label=PowerShell 7 fixture=abd runtime=7.6.10 utility=7.0.0.0 command=CmdletInfo resolution=unique status=0 script-sha256=bc8895b36f48f906fd45891c8c74df3437203b430234ca3483e43754eb448c30 digest-type=System.String digest=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 verify-type=System.Boolean verify=False source-sentinel=unchanged cleanup=verified evaluations=2 native-credit=none"
                }
            ],
            "commandProvenance": "Unique unqualified CmdletInfo bound to trusted Utility manifest and exported command, same ImplementingType and validated assembly origin; three resolution checks.",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.",
            "scope": "Two fixed literal evaluations per child, four children total across Desktop/Core; supplemental evidence only, no additional mandatory M08 slots or invocations. Historical A2 missing-file and wrapper evidence retained separately.",
            "decision": "VERIFIED"
        },
        "proof": {
            "kind": "native",
            "sourceId": "m08.archive-integrity",
            "scope": "exact-native",
            "runId": "48214033410",
            "jobId": "147997171479",
            "commit": "e05fbd97117b6b74c8ddacf237dab744e82b9d3e",
            "command": "(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'",
            "phase": "literal abc, literal abd",
            "runtime": "Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo",
            "observed": "abc=True (System.Boolean, status 0, log line 641); abd=False (System.Boolean, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified",
            "oracle": "Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation."
        }
    }
}


def validate_gap_adjudication(catalog, evidence_map, catalog_bytes):
    """Validate recorded evidence consistency, not live GitHub provenance.

    Historical A1/A2 wrapper evidence is distinct from C01 literal proofs.
    A representative slot alone is not proof of a different expression.
    """
    import hashlib
    import json
    from collections import Counter

    def fail(detail):
        return ["FMA-10.01 evidence map: " + detail]

    blob = hashlib.sha1(b"blob " + str(len(catalog_bytes)).encode("ascii")
                        + b"\0" + catalog_bytes).hexdigest()
    try:
        if evidence_map["catalogBlob"] != blob:
            return fail("catalog blob mismatch")
        summary = evidence_map["candidateAdjudication"]
        if (any(summary.get(k) != value for k, value in FMA_SOURCE.items())
                or summary.get("finding") != "FMA-10.01"
                or summary.get("attempt") != 1
                or summary.get("sourceCatalogBlob") != "063951f0f5e21d11541ed78ef3d9430f5481c949"
                or [summary.get(k) for k in ("mandatoryCells", "verified", "hold", "otherCells")]
                != [24, 24, 0, 696]
                or json.dumps(summary.get("literalSource"), sort_keys=True)
                != json.dumps(FMA_LITERAL_SOURCE, sort_keys=True)):
            return fail("source or decision totals mismatch")
        pairs = [(record, variant) for record in catalog["records"]
                 for variant in record["variants"]]
        rows = evidence_map["records"]
        ids = [variant["variantId"] for _, variant in pairs]
        if (len(ids) != 720 or len(set(ids)) != 720
                or [row["variantId"] for row in rows] != ids):
            return fail("missing, duplicate or reordered variant")
        if dict(Counter(row["classification"] for row in rows)) != evidence_map["counts"]:
            return fail("historical classification counts mismatch")
        counts = Counter()
        for (record, variant), row in zip(pairs, rows):
            env = variant["environmentId"]
            if (row["environment"] != env or row["catalogStatus"] != variant["status"]
                    or row["syntax"] != variant["syntax"]):
                return fail("catalog cell mismatch")
            if record["intentId"] not in GAP_INTENTS:
                if ("adjudication" in row or "historicalA2" in row or row["candidateEvidence"] != "PENDING"
                        or row["nativeCredit"] is not False
                        or variant["status"] in ("native-verified", "planned-native")):
                    return fail("unapproved native credit outside mandatory gap")
                counts["other"] += 1
                continue
            op = record["intentId"].rsplit(".", 1)[1]
            archive = op in ("create-archive", "extract-archive")
            ps = env.startswith("windows-powershell-")
            cmd = env == "windows-cmd"
            literal = ps and not archive
            if literal != (variant["variantId"] in FMA_LITERAL_PROOFS):
                return fail("literal scope mismatch")
            if literal:
                expected_literal = FMA_LITERAL_PROOFS[variant["variantId"]]
                if (json.dumps(row["adjudication"], sort_keys=True)
                        != json.dumps(expected_literal["adjudication"], sort_keys=True)
                        or variant["evidence"] != expected_literal["proof"]):
                    return fail("C01 literal proof mismatch")
                a = row["historicalA2"]
            else:
                if "historicalA2" in row:
                    return fail("unexpected historical A2 record")
                a = row["adjudication"]
            group = "A1" if archive else "A2"
            decision = "VERIFIED"
            status = "native-verified"
            label = FMA_LABELS[env]
            if (row["classification"] != "planned-gap" or row["planned"]["group"] != group
                    or row["candidateEvidence"] != decision or row["nativeCredit"] is not True
                    or a["decision"] != ("HOLD" if literal else decision) or variant["status"] != status
                    or a["catalogCommand"] != variant["syntax"] or a["group"] != group):
                return fail("decision or native credit mismatch")
            if (any(a.get(k) != value for k, value in FMA_SOURCE.items())
                    or a["jobId"] != FMA_JOBS[env]):
                return fail("run, job or commit mismatch")
            if (a["slotRecord"] != f"M08 {label} {group}: VERIFIED"
                    or not a["toolRecord"].startswith(f"M08 tool label={label} group={group} ")
                    or not a["evidenceRecord"].startswith(f"M08 {label} {group} evidence=")
                    or not all(clean_code(a.get(k)) for k in (
                        "runtime", "actualInvocation", "fixture", "oracle", "reason", "resolution"))):
                return fail("missing native context")
            if archive:
                phases = ("create", "missing-source") if op == "create-archive" else ("extract", "occupied")
                expected_status = (0, 2)
            elif op == "verify-sha256" and not cmd:
                phases = ("verify-good", "verify-changed", "missing")
                expected_status = (0, 2, 2) if ps else (0, 1, 1)
            else:
                phases = ("digest-good", "digest-changed", "missing")
                expected_status = (0, 0, 2147942402) if cmd else ((0, 0, 2) if ps else (0, 0, 1))
            if (tuple(p["phase"] for p in a["phases"]) != phases
                    or tuple(p["status"] for p in a["phases"]) != expected_status
                    or any(type(p["status"]) is not int
                           or not re.fullmatch(r"[0-9a-f]{64}", p["scriptSha256"])
                           or not clean_code(p.get("invocation"))
                           or not clean_code(p.get("observed")) for p in a["phases"])):
                return fail("phase, status or script fingerprint mismatch")
            proof = variant["evidence"]
            if literal:
                if (not a["reason"].startswith("HOLD:")
                        or "CommandInfo" not in a["reason"]
                        or not a["commandProvenance"].startswith(
                            "FunctionInfo" if env.endswith("5.1") else "CmdletInfo")):
                    return fail("historical direct PowerShell HOLD mismatch")
            else:
                observed = ", ".join(f"{p['phase']}={p['status']}" for p in a["phases"])
                observed += "; " + a["evidenceRecord"].split(" evidence=", 1)[1]
                if cmd and op == "verify-sha256":
                    if "independent comparison" not in a["reason"] or "no native mismatch exit" not in a["reason"]:
                        return fail("CMD verification scope mismatch")
                    observed += "; independent comparison, shared digest calls"
                expected = {
                    "kind": "native", "sourceId": record["categoryId"], "scope": "exact-native",
                    "runId": a["runId"], "jobId": a["jobId"], "commit": a["commit"],
                    "command": a["catalogCommand"], "phase": ", ".join(phases),
                    "runtime": a["runtime"], "observed": observed, "oracle": a["oracle"],
                }
                if proof != expected:
                    return fail("catalog native proof mismatch")
                if ps and not variant["syntax"].endswith(" -ErrorAction Stop"):
                    return fail("PowerShell archive operand mismatch")
            counts[decision] += 1
        if counts != {"VERIFIED": 24, "other": 696}:
            return fail("decision totals mismatch")
    except (TypeError, ValueError, KeyError, IndexError, AttributeError):
        return fail("malformed adjudication")
    return []
