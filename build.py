"""Rebuild the README tables and embedded picker data. Python 3.9+, no network."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
with (ROOT / "models.csv").open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source))

groups = {"core": "First choices", "next": "Strong alternatives",
          "special": "Specialists", "server": "Large servers and clusters"}
by_name = {}
for item in rows:
    r = item["repo"]
    assert re.fullmatch(r"[\w.-]+/[\w.-]+", r) and item["tier"] in groups
    name = r.split("/")[1]
    assert name not in by_name, name
    by_name[name] = item
    assert item["card"] == "https://huggingface.co/" + r
    assert re.fullmatch(r"https://huggingface\.co/[\w.-]+/[\w.-]+/tree/main(?:/[\w.-]+)?", item["weights"])
    link = urlsplit(item["license_url"])
    assert link.scheme == "https" and link.netloc in {"huggingface.co", "www.apache.org", "opensource.org"}
    for key in ("download_gb", "projector_gb"):
        item[key] = float(item[key])
    for key in ("vram_gb", "system_gb"):
        item[key] = int(item[key]) if item[key] else None
    assert 0 < item["download_gb"] < item["vram_gb"]
    assert not item["system_gb"] or item["system_gb"] > item["download_gb"]
    assert (item["projector_gb"] > 0) == bool(item["projector"])
    assert item["why"] and item["tasks"] and item["license"]
    assert all("|" not in str(v) for v in item.values())
    files = item["files"].split()
    for f in files + item["projector"].split():
        assert re.fullmatch(r"[\w][\w.-]*(?:/[\w][\w.-]*)?\.gguf", f), f
    if len(files) > 1:
        for i, f in enumerate(files, 1):
            assert f.endswith(f"-{i:05d}-of-{len(files):05d}.gguf")
    if not files:
        assert item["weights"] == item["card"] + "/tree/main"

def size(x):
    return f"{x * 1000:.0f} MB" if x < 1 else f"{x:g} GB"

def name_link(x):
    return f"[{x['repo'].split('/')[1]}]({x['card']})"

def file_link(x):
    return f"[{x['format']}]({x['weights']})"

def budget(x):
    return f"{x} GB" if x else "—"

def table(headers, data):
    out = [headers, ["---"] * len(headers), *data]
    return "\n".join("| " + " | ".join(row) + " |" for row in out)

short = [
    ("LFM2.5-1.2B-Instruct", "Extract fields from short text"),
    ("Qwen3.5-2B", "Short chats on a laptop"),
    ("Qwen3.5-4B", "Summarize notes and forms"),
    ("Qwen3.5-9B", "Everyday writing and quick code edits"),
    ("gemma-4-12B-it", "Multilingual chat, images and short audio"),
    ("gpt-oss-20b", "Text reasoning and tools"),
    ("gemma-4-26B-A4B-it", "Fast multilingual chat"),
    ("Qwen3.8-27B", "Code review and reasoning"),
    ("gemma-4-31B-it", "Translation and document review"),
    ("Qwen4-35B-A3B", "Longer coding and tool sessions"),
    ("Qwen3-Coder-Next", "Dedicated coding assistant"),
    ("gpt-oss-120b", "Large text reasoning model"),
    ("Mistral-Small-4-119B-2603", "Multilingual reasoning with vision"),
    ("Qwen3.8-Flash-Next", "Long coding tasks on a larger machine"),
    ("GLM-5.3-Flash", "Large multimodal coding projects"),
]
quick = table(["GPU", "System", "Start with", "File size", "Best use"],
              [[budget(x["vram_gb"]), budget(x["system_gb"]), name_link(x),
                f"{size(x['download_gb'])} · {file_link(x)}", use]
               for k, use in short for x in [by_name[k]]])
packs = [
    ("Small laptop", ["Qwen3.5-4B", "Qwen3-Embedding-0.6B"], []),
    ("Notes and meetings", ["gemma-4-12B-it", "whisper-large-v3-turbo",
                            "Qwen3-Embedding-0.6B", "Qwen3-Reranker-0.6B"], ["gemma-4-12B-it"]),
    ("Code and scanned documents", ["Qwen3.8-27B", "LightOnOCR-2-1B",
                                     "Qwen3-Embedding-0.6B", "Qwen3-Reranker-0.6B"], ["Qwen3.8-27B"]),
]
pack_rows = []
for caption, keys, extras in packs:
    disk = sum(by_name[k]["download_gb"] for k in keys)
    disk += sum(by_name[k]["projector_gb"] for k in extras)
    labels = [name_link(by_name[k]) + (" + projector" if k in extras else "") for k in keys]
    pack_rows.append([caption, ", ".join(labels), f"~{disk:.2f} GB"])
archive = table(["Use", "Files", "Disk"], pack_rows)
sections = []
for tier, title in groups.items():
    info = []
    for x in rows:
        if x["tier"] != tier:
            continue
        count = len(x["files"].split())
        extra = f" · {count} parts" if count > 1 else ""
        label = f"{file_link(x)} · {size(x['download_gb'])}{extra}"
        info.append([name_link(x), label, budget(x["vram_gb"]), budget(x["system_gb"]),
                     x["why"], f"[{x['license']}]({x['license_url']})"])
    sections.append("### " + title + "\n\n" + table(
        ["Model", "Download", "GPU", "System", "Why keep it", "License"], info))

def update(filename, changes):
    path = ROOT / filename
    text = path.read_text(encoding="utf-8")
    for key, content in changes.items():
        start, end = f"<!-- start:{key} -->", f"<!-- end:{key} -->"
        assert text.count(start) == text.count(end) == 1
        text = text[:text.index(start) + len(start)] + "\n\n" + content + "\n\n" + text[text.index(end):]
    path.write_text(text, encoding="utf-8")

update("README.md", {"short": quick, "packs": archive, "all": "\n\n".join(sections)})
payload = json.dumps(rows, ensure_ascii=False, indent=2, allow_nan=False).replace("<", r"\u003c")
update("index.html", {"data": '<script type="application/json" id="data">' + payload + "</script>"})
# Link each selected part to the Hub's size, hash and download control.
sums = {}
for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, path = line.split("  ", 1)
    assert re.fullmatch(r"[a-f0-9]{64}", digest) and path not in sums
    sums[path] = digest
index = [
    "# Download the weights",
    "[Back to the guide](README.md) · [Offline picker](index.html) · [SHA-256 list](SHA256SUMS)",
    "Choose a model below. Each GGUF link opens its Hugging Face file page with the size, "
    "SHA-256 and **Download file** button. For a split build, download every numbered part "
    "to the same directory, then open part 1. Media projectors are optional for text. "
    "For native checkpoints keep the entire publisher package.",
    "The commands below preview transfers using the [Hugging Face CLI]"
    "(https://huggingface.co/docs/huggingface_hub/main/en/guides/cli). Check the size and license, "
    "then remove `--dry-run` to download. They use the current main revision.",
    "The SHA-256 list records the hashes shown on the 56 linked GGUF and projector pages "
    "on 12 December 2026. These are publisher or converter metadata. I did not download and hash the weights. "
    "For files saved with these commands, run `sha256sum --ignore-missing -c SHA256SUMS`"
    " from the parent directory on GNU/Linux. This skips missing files, so check every expected part is present. "
    "A changed upstream revision can change the digest. Native repositories are excluded.",
]
for tier, title in groups.items():
    section = [x for x in rows if x["tier"] == tier]
    index.append("## " + title)
    summary = []
    for x in section:
        base = x["weights"].split("/tree/main")[0]
        owner = base.removeprefix("https://huggingface.co/")
        name = x["repo"].split("/")[1]
        files = x["files"].split()
        urls = []
        for i, f in enumerate(files, 1):
            label = "GGUF" if len(files) == 1 else f"Part {i}"
            urls.append(f"[{label}]({base}/blob/main/{f})")
            assert sums.pop(name + "/" + f)
        extra = "—"
        if x["projector"]:
            f = x["projector"]
            extra = f"[{size(x['projector_gb'])}]({base}/blob/main/{f})"
            assert sums.pop(name + "/" + f)
        summary.append([name_link(x), x["format"], size(x["download_gb"]),
                        " · ".join(urls) or f"[Full package]({x['weights']})", extra])
    index.append(table(["Publisher model", "Format", "Size", "Required downloads", "Media projector"], summary))
    for x in section:
        base = x["weights"].split("/tree/main")[0]
        owner = base.removeprefix("https://huggingface.co/")
        name = x["repo"].split("/")[1]
        cmd = " ".join(["hf", "download", owner, *x["files"].split(), "--local-dir", "./" + name, "--dry-run"])
        if x["projector"]:
            cmd += f"\n# Optional media projector\nhf download {owner} {x['projector']} --local-dir ./{name} --dry-run"
        fence = "```"
        index.append(f"<details>\n<summary>{name} · preview the download</summary>\n\n"
                     f"{fence}sh\n{cmd}\n{fence}\n\n</details>")
assert not sums, "Remove stale checksum entries"
(ROOT / "DOWNLOADS.md").write_text("\n\n".join(index) + "\n", encoding="utf-8")

print(f"Built {len(rows)} entries. Verify updated sources and dates before publication.")
