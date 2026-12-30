"""Optional local differential test. The Blood package has no Python dependency."""

# SPDX-License-Identifier: LGPL-2.1-or-later
import argparse
import ast
import datetime
import importlib
import json
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from collections import defaultdict

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "reference", type=pathlib.Path, help="Trusted python-stdnum checkout"
)
args = parser.parse_args()
reference = args.reference.resolve()
package = pathlib.Path(__file__).resolve().parents[1]
if not (reference / "stdnum" / "__init__.py").exists():
    parser.error("The supplied path does not contain stdnum/__init__.py")
sys.path.insert(0, str(reference))
warnings.simplefilter("ignore", DeprecationWarning)
from stdnum.exceptions import ValidationError

valid = re.findall(
    r'^        "([\w.]+)" => stdnum\.',
    (package / "registry.blood").read_text(encoding="utf-8"),
    re.M,
)
if len(valid) != 249:
    raise SystemExit("Unexpected registry size")
globs = {m: vars(importlib.import_module("stdnum." + m)) for m in valid}
mods = {
    m: ast.parse(
        (
            reference / "stdnum" / pathlib.Path(*m.split(".")).with_suffix(".py")
        ).read_text(encoding="utf-8")
    )
    for m in valid
}


def root(m, fn):
    return "stdnum." + m.replace("do.", "r#do.") + "." + fn


def write(path, s):
    (out / path).write_text(s, encoding="utf-8")


# Extract literals from doctests without executing doctest statements.
def cases(m):
    t = ast.get_docstring(mods[m]) or ""
    p = reference / "tests" / ("test_" + m.replace(".", "_") + ".doctest")
    if p.exists():
        t += "\n" + p.read_text(encoding="utf8")
    for line in t.splitlines():
        if line.startswith(">>> "):
            try:
                n = ast.parse(line[4:])
            except SyntaxError:
                continue
            for a in ast.walk(n):
                if (
                    isinstance(a, ast.Call)
                    and a.args
                    and isinstance(a.args[0], ast.Constant)
                    and isinstance(a.args[0].value, str)
                ):
                    yield a.args[0].value
        elif (
            line.startswith("... ")
            and re.fullmatch("[a-zA-Z0-9 -./]+", line[4:])
            and re.search("[0-9]", line)
        ):
            yield line[4:].strip()
    yield from [
        "",
        "0",
        "123456789",
        "1234567890",
        "NOT_VALID",
        "０１２‒３",
        "9999999999999999999999999999999999999999",
    ]


def expected(m, s):
    try:
        value = globs[m]["validate"](s)
    except ValidationError as err:
        return "!" + type(err).__name__
    except Exception:
        return None
    # Some platforms omit leading zeroes in strftime("%Y"). Rebuild only
    # single-field GS1 dates that match the reference's own date encoding.
    if m == "gs1_128" and value.startswith(("7250", "7251")):
        fields = globs[m]["info"](s)
        ai = value[:4]
        date = fields.get(ai)
        if len(fields) == 1 and isinstance(date, datetime.date) and date.year < 1000:
            suffix = "%m%d" if ai == "7250" else "%m%d%H%M"
            if value == ai + date.strftime("%Y" + suffix):
                return ai + f"{date.year:04d}" + date.strftime(suffix)
    return value


def collect():
    results = []
    for m in valid:
        data = list(dict.fromkeys(cases(m)))[:200]
        for s in data[:60]:
            if (
                s
                and (v := expected(m, s))
                and isinstance(v, str)
                and not v.startswith("!")
            ):
                data.extend(
                    [
                        v,
                        s.lower(),
                        s + "0",
                        s[:-1],
                        s[:-1] + ("1" if s[-1] == "0" else "0"),
                    ]
                )
        for s in dict.fromkeys(data):
            if len(s) > 250 or any(x in s for x in "\t\r\n\x00"):
                continue
            v = expected(m, s)
            if isinstance(v, str) and not any(x in v for x in "\t\r\n\x00"):
                results.append((m, s, v))
    return results


def runner():
    write(
        "probe.blood",
        r"""namespace stdnum.probe

pub fn main() fails { std.sys.IoError, std.Malformed } {
    provide { std.sys.Host } {
        let data = std.sys.Stdio.read_all_bytes(std.u64.MAX)?.to_str()?
        for line in data.lines() {
            let fields = line.split("\t")
            if fields.len() != 2 { continue }
            let result = try { stdnum.validate(fields[0], fields[1])? } catch {
                stdnum.ValidationError.InvalidComponent => "!InvalidComponent"
                stdnum.ValidationError.InvalidChecksum => "!InvalidChecksum"
                stdnum.ValidationError.InvalidFormat => "!InvalidFormat"
                stdnum.ValidationError.InvalidLength => "!InvalidLength"
            }
            std.sys.Stdio.write_out("$result\n")?
        }
    }
}""",
    )


# Compare scalar helpers on successful examples, including check digits.
def scalar_cases(vs):
    runner()
    bank = defaultdict(list)
    for m, s, v in vs:
        if v and v[0] != "!":
            bank[m].append((s, v))
    bank["iso9362"] = bank["bic"]
    extras = {}
    lines = []
    for m in valid:
        src = (
            out / "src" / pathlib.Path(*m.split(".")).with_suffix(".blood")
        ).read_text(encoding="utf8")
        for fn, rt in re.findall(
            r"pub fn (\w+)\(input: str\) -> (str|i64|bool|Option<i64>) (?:needs .*? )?fails ",
            src,
        ):
            if (
                fn.startswith("_")
                or fn == "validate"
                or fn.endswith("_with")
                or fn not in globs[m]
                or fn.startswith("check_")
            ):
                continue
            f = globs[m][fn]
            key = m + "." + fn
            sample = list(bank[m][:15])
            if fn in ("calc_check_digit", "calc_check_digits"):
                sample = [
                    (v[: -1 if fn.endswith("digit") else -2], v) for s, v in sample
                ]
            for s, v in sample:
                if not s:
                    continue
                try:
                    r = f(s)
                except Exception:
                    continue
                if r is None:
                    r = ""
                if isinstance(r, datetime.date):
                    r = r.isoformat()
                if isinstance(r, bool):
                    r = str(r).lower()
                if isinstance(r, int):
                    r = str(r)
                if not isinstance(r, str) or any(x in r for x in "\r\n\t"):
                    continue
                extras[key, s] = r
            call = root(m, fn) + "(s)?"
            if rt == "Option<i64>":
                call = (
                    "match " + call + ' { .Some(v) => std.text.show(v), .None => "" }'
                )
            elif rt != "str":
                call = "std.text.show(" + call + ")"
            lines.append("        " + json.dumps(key) + " => " + call + ",")
    p = out / "probe.blood"
    s = p.read_text(encoding="utf8").replace(
        "stdnum.validate(fields[0], fields[1])", "apply(fields[0], fields[1])"
    )
    s += (
        "\npriv fn apply(key: str, s: str) -> str needs { std.sys.Clock } fails { stdnum.ValidationError } {\n    match key {\n"
        + "\n".join(lines)
        + "\n        _ => stdnum.validate(key, s)?\n    }\n}\n"
    )
    write("probe.blood", s)
    return [(key, s, v) for (key, s), v in extras.items()]


def mutations(orig):
    rng = random.Random(87)
    data = []

    for m in valid:
        seeds = list(
            dict.fromkeys(v for mm, s, v in orig if mm == m and v and v[0] != "!")
        )
        for j in range(120):
            if seeds and j < 80:
                n = rng.choice(seeds)
                i = rng.randrange(len(n))
                s = n[:i] + rng.choice("0A-./123XÉø人 ") + n[i + 1 :]
            else:
                s = "".join(
                    rng.choices(
                        "0123456789" if j % 2 else "01?B/é。９👀",
                        k=rng.randrange(1, 31),
                    )
                )
            v = expected(m, s)
            if isinstance(v, str):
                data.append((m, s, v))
    return data


with tempfile.TemporaryDirectory() as tmp:
    work = pathlib.Path(tmp)
    out = work / "stdnum"
    # Copy just the library. The repository also contains a workspace,
    # a separate consumer and, on CI, a checkout of the Python reference.
    out.mkdir()
    for path in [*package.glob("*.blood"), package / "package.lock"]:
        if path.name != "workspace.blood":
            shutil.copyfile(path, out / path.name)
    for directory in ("src", "data", "online", "tests"):
        shutil.copytree(package / directory, out / directory)
    valid_cases = collect()
    scalar = scalar_cases(valid_cases)
    altered = mutations(valid_cases)
    cases_to_run = valid_cases + scalar + altered
    binary = work / ("probe.exe" if os.name == "nt" else "probe")
    subprocess.run(
        ["blood", "build", "stdnum.probe.main", "--dev", "-o", str(binary)],
        cwd=out,
        env={**os.environ, "BLOOD_DB": str(work / "db")},
        check=True,
    )
    payload = "".join(f"{k}\t{x}\n" for k, x, _ in cases_to_run)
    result = subprocess.run(
        [str(binary)], input=payload.encode(), stdout=subprocess.PIPE, check=True
    )
    rows = result.stdout.decode().replace("\r\n", "\n").split("\n")
    if len(rows) != len(cases_to_run) + 1 or rows[-1] != "":
        raise SystemExit("Unexpected number of output lines")
    errors = 0
    for (name, value, expected_value), actual in zip(cases_to_run, rows):
        if expected_value != actual:
            errors += 1
            if errors <= 20:
                print(name, repr(value), repr(expected_value), repr(actual))
    print(
        f"{len(valid_cases)} validations, {len(scalar)} helpers, {len(altered)} mutations, {errors} differences"
    )
    if errors:
        raise SystemExit(1)
