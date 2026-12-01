"""Build the WorkBuddy Expert ZIP from the current data-analysis skill."""

import argparse
import hashlib
import json
import re
import struct
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parents[1]
SKILL = "data-analysis-skills"
EXPERT = "cabbage-lab-data-analysis-expert"
AVATAR = "avatars/expert.png"
MAX_PACKAGE_BYTES = 20_000_000


def read_skill():
    directory = ROOT / "skills" / SKILL
    entry = (directory / "SKILL.md").read_text(encoding="utf-8")
    opening, header, _ = entry.split("---\n", 2)
    version = re.search(r"^version: (\d+\.\d+\.\d+)$", header, re.MULTILINE)
    if opening or not version or not re.search(rf"^name: {SKILL}$", header, re.MULTILINE):
        raise ValueError(f"Expected versioned {SKILL} frontmatter")

    patterns = ("SKILL.md", "assets/*.html", "scripts/*.py", "industries/*.md", "references/*.md")
    files = {}
    for pattern in patterns:
        for path in sorted(directory.glob(pattern)):
            if not path.is_file() or path.name.startswith("."):
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(directory):
                raise ValueError(f"Unexpected linked skill resource: {path}")
            files[path.relative_to(directory).as_posix()] = path.read_bytes()

    references = set(re.findall(r"`((?:assets|scripts|industries|references)/[\w./-]+)`", entry))
    missing = references - files.keys()
    if missing:
        raise ValueError(f"Missing skill resources: {', '.join(sorted(missing))}")
    return version[1], files


def expert_files(version):
    manifest = json.loads((SOURCE / "expert.json").read_text(encoding="utf-8"))
    if len(manifest["quickPrompts"]) != 3 or len(manifest["tags"]) != 3:
        raise ValueError("Expected three quick prompts and three tags")
    if not 40 <= len(manifest["displayDescription"]["zh"]) <= 50:
        raise ValueError("Expected a Chinese marketplace description of 40–50 characters")

    avatar = (SOURCE / AVATAR).read_bytes()
    if (not 24 <= len(avatar) <= 500_000 or avatar[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
            or struct.unpack(">II", avatar[16:24]) != (512, 512)):
        raise ValueError("Expected a 512×512 PNG avatar of at most 500 KB")

    agent_path = f"agents/{EXPERT}.md"
    manifest.update(
        name=EXPERT,
        plugin=EXPERT,
        version=version,
        description=manifest["displayDescription"]["en"],
        expertType="agent",
        agentName=EXPERT,
        agents=[f"./{agent_path}"],
        skills=[f"./skills/{SKILL}"],
        avatar=AVATAR,
        defaultInitPrompt=manifest["quickPrompts"][0],
    )
    agent = {key: manifest[key] for key in ("description", "displayName", "profession")}
    agent.update(name=EXPERT, skills=[SKILL])
    frontmatter = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in agent.items())
    body = (SOURCE / "agent.md").read_text(encoding="utf-8")
    return {
        ".codebuddy-plugin/plugin.json": (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode(),
        agent_path: f"---\n{frontmatter}\n---\n\n{body}".encode(),
        AVATAR: avatar,
        "README.md": (SOURCE / "README.md").read_bytes(),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
    }


def build(output_dir):
    version, skill_files = read_skill()
    files = expert_files(version)
    files.update({f"skills/{SKILL}/{name}": data for name, data in skill_files.items()})
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / f"{EXPERT}-v{version}.zip"
    with TemporaryDirectory(dir=output_dir, prefix=".workbuddy-") as directory:
        candidate = Path(directory) / output.name
        with ZipFile(candidate, "x") as archive:
            for path, data in sorted(files.items()):
                entry = ZipInfo(f"{EXPERT}/{path}", (2020, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
        size = candidate.stat().st_size
        if size > MAX_PACKAGE_BYTES:
            raise ValueError(f"Expert ZIP is {size:,} bytes, above the {MAX_PACKAGE_BYTES:,}-byte limit")
        with ZipFile(candidate) as archive:
            if archive.testzip() is not None or len(archive.infolist()) != len(files):
                raise ValueError("Expert ZIP integrity check failed")
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        candidate.replace(output)
    print(f"WorkBuddy ZIP: {len(files)} files, {size:,} bytes")
    print(f"SHA-256: {digest}  {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="directory for the generated Expert ZIP")
    args = parser.parse_args()
    try:
        build(args.output_dir)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Could not package WorkBuddy Expert: {error}\n")


if __name__ == "__main__":
    main()
