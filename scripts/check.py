"""Read-only local checks for Hunyuan 3D jobs."""
import argparse
import hashlib
import json
import struct
from pathlib import Path


def inspect(path, faces):
    with path.open("rb") as f:
        magic, version, size, length, kind = struct.unpack("<4sIII4s", f.read(20))
        if (magic, version, kind) != (b"glTF", 2, b"JSON") or size != path.stat().st_size or length > size-20:
            raise ValueError("Invalid or incomplete GLB")
        doc = json.loads(f.read(length))
        n, tag = struct.unpack("<I4s", f.read(8))
        if tag != b"BIN\0" or n + f.tell() > size or n < doc["buffers"][0]["byteLength"]:
            raise ValueError("Missing or truncated binary chunk")
    primitives = [p for m in doc["meshes"] for p in m["primitives"]]
    total = 0
    for p in primitives:
        idx = p["indices"] if "indices" in p else p["attributes"]["POSITION"]
        count = doc["accessors"][idx]["count"]
        if p.get("mode", 4) != 4 or count % 3:
            raise ValueError("Review non-triangle mesh")
        total += count // 3
    images = doc.get("images", [])
    external = any("uri" in item and not item["uri"].startswith("data:")
                   for item in images + doc["buffers"])
    print(json.dumps(dict(file=path.name, bytes=size, triangles=total, external=external,
                          **{k:len(doc.get(k, [])) for k in ("images","textures","skins","animations")})))
    return bool(total and images and doc.get("textures") and not external and
                (faces is None or faces == total))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check")
    check.add_argument("image", type=Path)
    check.add_argument("ledger", type=Path)
    model = sub.add_parser("inspect")
    model.add_argument("file", type=Path)
    model.add_argument("--faces", type=int)
    a = parser.parse_args()
    if a.command == "inspect":
        return inspect(a.file, a.faces)
    digest = hashlib.sha256(a.image.read_bytes()).hexdigest()
    found = digest in a.ledger.read_text(encoding="utf-8-sig").lower()
    print(digest, "MATCH: review before submitting" if found else "No hash match; verify assets")
    return not found and a.image.stat().st_size > 0


if __name__ == "__main__":
    try:
        raise SystemExit(0 if main() else 2)
    except (OSError, ValueError, KeyError, IndexError, TypeError, struct.error) as exc:
        print("Review:", exc)
        raise SystemExit(2)
