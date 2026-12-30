"""Build the WorkBuddy Expert ZIP from the current data-analysis skill."""

import argparse
import hashlib
import json
import re
import struct
import zlib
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
    version = re.search(r"^metadata:\n  version: (\d+\.\d+\.\d+)$", header, re.MULTILINE)
    if opening or not version or not re.search(rf"^name: {SKILL}$", header, re.MULTILINE):
        raise ValueError(f"Expected {SKILL} frontmatter with metadata.version")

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


def png_chunks(data):
    offset = 8  # Skip the PNG signature.
    while offset + 12 <= len(data):
        size, kind = struct.unpack_from(">I4s", data, offset)
        end = offset + 8 + size
        if end + 4 > len(data):
            raise ValueError("Truncated PNG avatar chunk")
        crc, = struct.unpack_from(">I", data, end)
        if zlib.crc32(data[offset + 4:end]) != crc:
            raise ValueError(f"Invalid PNG avatar checksum for {kind!r}")
        yield kind, data[offset + 8:end]
        offset = end + 4
        if kind == b"IEND":
            if size or offset != len(data):
                raise ValueError("Invalid PNG avatar terminator")
            return
    raise ValueError("Missing PNG avatar terminator")


def validate_avatar(data):
    if len(data) > 500_000 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Expected a PNG avatar of at most 500 KB")
    chunks = png_chunks(data)
    kind, header = next(chunks)
    if kind != b"IHDR" or len(header) != 13 or struct.unpack_from(">II", header) != (512, 512):
        raise ValueError("Expected a 512×512 PNG avatar")

    # ZIP checksums also pass for a truncated source file. Check the PNG stream
    # before replacing an existing archive, bounding output even for 16-bit RGBA.
    compressed = b"".join(payload for kind, payload in chunks if kind == b"IDAT")
    decoder = zlib.decompressobj()
    try:
        pixels = decoder.decompress(compressed, 512 * 512 * 8 + 1024)
    except zlib.error as error:
        raise ValueError("Corrupt PNG avatar data") from error
    if not pixels or not decoder.eof or decoder.unused_data:
        raise ValueError("Invalid or incomplete PNG avatar data")


def expert_files(version):
    manifest = json.loads((SOURCE / "expert.json").read_text(encoding="utf-8"))
    if len(manifest["quickPrompts"]) != 3 or len(manifest["tags"]) != 3:
        raise ValueError("Expected three quick prompts and three tags")
    if not 40 <= len(manifest["displayDescription"]["zh"]) <= 50:
        raise ValueError("Expected a Chinese marketplace description of 40–50 characters")

    avatar = (SOURCE / AVATAR).read_bytes()
    validate_avatar(avatar)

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
