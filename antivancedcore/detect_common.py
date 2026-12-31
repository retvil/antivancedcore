"""Shared helpers for the per-brand detect engines.

Every ``brands/<name>/<name>_detect.py`` used to carry its own byte-identical
copies of the registry-enum, PowerShell, schtasks, and LZ4 helpers below
(~120 lines x 10 brands). They live here now; each engine re-imports them so
existing call sites keep the same local names.
"""

from __future__ import annotations

import struct
import subprocess

import winreg

#: Both hives the brand vectors can live in (machine-wide + per-user).
HIVES: tuple[int, int] = (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER)


def reg_enum_values(hive: int, path: str) -> list[tuple[str, str]]:
    """Return (name, value) string pairs; empty list on any error."""
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_READ) as key:
            result = []
            i = 0
            while True:
                try:
                    name, value, _ = winreg.EnumValue(key, i)
                    if isinstance(value, str):
                        result.append((name, value))
                    i += 1
                except OSError:
                    break
            return result
    except OSError:
        return []


def reg_enum_subkey_names(hive: int, path: str) -> list[str]:
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_READ) as key:
            names = []
            i = 0
            while True:
                try:
                    names.append(winreg.EnumKey(key, i))
                    i += 1
                except OSError:
                    break
            return names
    except OSError:
        return []


def reg_get_string(hive: int, path: str, value_name: str) -> str | None:
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_READ) as key:
            value, _ = winreg.QueryValueEx(key, value_name)
            return value if isinstance(value, str) else None
    except OSError:
        return None


def reg_enum_value_names(hive: int, path: str) -> list[str]:
    """Value names of any type (unlike reg_enum_values, which keeps strings only)."""
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_READ) as key:
            names = []
            i = 0
            while True:
                try:
                    names.append(winreg.EnumValue(key, i)[0])
                    i += 1
                except OSError:
                    break
            return names
    except OSError:
        return []


def reg_delete_tree(hive: int, path: str) -> None:
    """Recursively delete a registry key with all its subkeys."""
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_ALL_ACCESS) as key:
            while True:
                try:
                    subkey = winreg.EnumKey(key, 0)
                except OSError:
                    break
                reg_delete_tree(hive, f"{path}\\{subkey}")
        winreg.DeleteKey(hive, path)
    except OSError as exc:
        raise OSError(f"{path}: {exc}") from exc


def ps_run_many(sections: list[tuple[str, str]]) -> list[str]:
    """Run several PowerShell snippets in ONE process; return outputs in order.

    ``sections`` is a list of ``(tag, script)`` pairs. Each script's stdout
    is captured and returned positionally, so the caller knows which output
    belongs to which tag. All snippets share a single ``powershell
    -NoProfile`` startup, saving the ~367ms process-launch cost on each
    subsequent snippet versus calling :func:`ps_run` per snippet.

    The combined command tags each snippet's output lines with its tag so the
    sections can be split back out even when a snippet emits nothing. A
    snippet that fails or emits no output yields an empty string for that
    slot (best-effort, mirroring :func:`ps_run`).

    >>> fw, dfd = ps_run_many([("fw", "<firewall ps>"), ("dfd", "<defender ps>")])
    """
    if not sections:
        return []
    # Build one combined command. Each snippet's output is prefixed with
    # "<tag>|" so the sections stay distinguishable in the shared stdout.
    # We emit a sentinel line between sections so an empty section still
    # produces a detectable boundary.
    parts: list[str] = ["[Console]::OutputEncoding=[Text.Encoding]::UTF8;"]
    for tag, script in sections:
        # Run the snippet, capture its lines, and re-emit each prefixed with
        # the tag. An empty snippet emits only the boundary sentinel.
        parts.append(
            f"$out_{tag} = @("
            + script.strip()
            + ");"
            f" $out_{tag} | ForEach-Object {{ '{tag}|' + $_ }};"
            f" '{tag}|__END__'"
        )
    combined = "; ".join(parts)
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Command", combined],
            capture_output=True,
            timeout=180,
        )
    except (OSError, subprocess.SubprocessError):
        return ["" for _ in sections]
    text = proc.stdout.decode("utf-8", errors="replace")
    # Split stdout back into per-tag buckets.
    buckets: dict[str, list[str]] = {tag: [] for tag, _ in sections}
    for line in text.splitlines():
        tag, sep, rest = line.partition("|")
        if sep and tag in buckets and rest != "__END__":
            buckets[tag].append(rest)
    return ["\n".join(buckets[tag]) for tag, _ in sections]


def ps_run(script: str) -> str:
    """Run a PowerShell snippet and return its stdout decoded as UTF-8."""
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Command", script],
            capture_output=True,
            timeout=120,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return proc.stdout.decode("utf-8", errors="replace")


def decode_schtasks(raw: bytes) -> str:
    """Decode schtasks CSV output (OEM codepage on most systems)."""
    for encoding in ("utf-8", "cp866", "cp1251"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def lz4_block_decompress(data: bytes, uncompressed_size: int) -> bytes:
    """Minimal LZ4 block decompressor (enough for Firefox mozlz4 files)."""
    out = bytearray()
    src = 0
    while len(out) < uncompressed_size and src < len(data):
        token = data[src]
        src += 1
        literal_len = token >> 4
        if literal_len == 15:
            while True:
                extra = data[src]
                src += 1
                literal_len += extra
                if extra != 255:
                    break
        out += data[src:src + literal_len]
        src += literal_len
        if src >= len(data) or len(out) >= uncompressed_size:
            break
        offset = struct.unpack_from("<H", data, src)[0]
        src += 2
        if offset == 0 or offset > len(out):
            raise ValueError("corrupt LZ4 block: invalid match offset")
        match_len = token & 0x0F
        if match_len == 15:
            while True:
                extra = data[src]
                src += 1
                match_len += extra
                if extra != 255:
                    break
        match_len += 4
        start = src - offset
        for j in range(match_len):
            out.append(out[start + j])
        src += match_len
    return bytes(out)


__all__ = [
    "HIVES",
    "reg_enum_values",
    "reg_enum_subkey_names",
    "reg_get_string",
    "reg_enum_value_names",
    "reg_delete_tree",
    "ps_run",
    "ps_run_many",
    "decode_schtasks",
    "lz4_block_decompress",
]
