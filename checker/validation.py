"""Stateless syntax checks. All positions in errors are one-based."""

import re
from datetime import datetime, timedelta, timezone
from string import ascii_lowercase, ascii_uppercase, digits

from .reference import STATES, TYPES

UPPER = str.maketrans(ascii_lowercase, ascii_uppercase)
IST = timezone(timedelta(hours=5, minutes=30))
LINES = re.compile(r"\r\n?|\n")
MIN_YEAR = 1800  # Plausibility policy, not an MCA registration rule.


def current_year():
    return datetime.now(IST).year


def issue(code, message, start=None, end=None):
    return {"code": code, "message": message, "start": start, "end": end or start}


def check_chars(text, offset, allowed, field, expected):
    bad = [i + offset + 1 for i, c in enumerate(text) if c not in allowed]
    if not bad:
        return []
    where = "Position" if len(bad) == 1 else "Positions"
    positions = ", ".join(map(str, bad))
    return [issue(field, f"{where} {positions}: {expected}.", bad[0], bad[-1])]


def check_cin(value, year):
    if len(value) != 21:
        return None, [issue("CIN_LENGTH", f"A CIN needs 21 characters. Found {len(value)}.")]
    listing, industry, state = value[0], value[1:6], value[6:8]
    date, kind, serial = value[8:12], value[12:15], value[15:]
    errors = []
    if listing not in "LU":
        errors.append(issue("LISTING", "Position 1: use L for listed or U for unlisted.", 1))
    errors += check_chars(industry, 1, digits, "INDUSTRY", "industry code needs five digits")
    if state not in STATES:
        errors += check_chars(
            state, 6, ascii_uppercase, "STATE_FORMAT", "state code needs two letters"
        ) or [issue("STATE", f"Positions 7–8: unrecognised state code {state}.", 7, 8)]
    bad_year = check_chars(date, 8, digits, "YEAR_FORMAT", "year needs four digits")
    if bad_year:
        errors += bad_year
    elif int(date) > year:
        errors.append(issue("FUTURE", f"Positions 9–12: {date} is later than {year}.", 9, 12))
    elif int(date) < MIN_YEAR:
        errors.append(
            issue(
                "YEAR",
                f"Positions 9–12: year {date} is outside the supported range ({MIN_YEAR}–{year}).",
                9,
                12,
            )
        )
    if kind not in TYPES:
        errors += check_chars(
            kind, 12, ascii_uppercase, "TYPE_FORMAT", "company type needs three letters"
        ) or [issue("TYPE", f"Positions 13–15: unrecognised company type {kind}.", 13, 15)]
    errors += check_chars(
        serial, 15, digits, "REGISTRATION", "registration number needs six digits"
    )
    if errors:
        return None, errors
    return {
        "entity": "Company",
        "listing": "Listed" if listing == "L" else "Unlisted",
        "state": STATES[state],
        "year": int(date),
        "companyType": TYPES[kind],
        "industryCode": industry,
        "registrationNumber": serial,
    }, []


def check_llpin(value):
    if re.fullmatch(r"[A-Z]{3}[0-9]{4}", value):
        return None, [issue("SEPARATOR", "Insert a hyphen after the first three letters.", 4)]
    if "-" in value:
        prefix, suffix = value.split("-", 1)
        if len(prefix) != 3:
            return None, [
                issue(
                    "PREFIX_LENGTH",
                    f"Use three letters before the hyphen. Found {len(prefix)} characters.",
                )
            ]
        if len(suffix) != 4:
            return None, [
                issue(
                    "SUFFIX_LENGTH",
                    f"Use four digits after the hyphen. Found {len(suffix)} characters.",
                )
            ]
    if len(value) != 8:
        return None, [
            issue(
                "LLPIN_LENGTH",
                f"An LLPIN needs eight characters, like AAA-1234. Found {len(value)}.",
            )
        ]
    errors = check_chars(
        value[:3], 0, ascii_uppercase, "PREFIX", "the prefix needs three letters"
    )
    if value[3] != "-":
        errors.append(issue("SEPARATOR", "Position 4: use a hyphen (-).", 4))
    errors += check_chars(value[4:], 4, digits, "SUFFIX", "use digits 0–9 after the hyphen")
    if errors:
        return None, errors
    return {
        "entity": "LLP",
        "listing": None,
        "state": None,
        "year": None,
        "companyType": "Limited liability partnership",
    }, []


def validate_line(raw, line, year):
    value = raw.strip().translate(UPPER)
    data, kind = None, None
    if len(value) > 128:
        errors = [
            issue(
                "LONG",
                f"Found {len(value):,} characters. Use one 21-character CIN or 8-character LLPIN per line.",
            )
        ]
    elif re.search(r"[,;]|\S{7,}\s+\S{7,}", value):
        errors = [
            issue(
                "MULTIPLE",
                "Use a separate line for each identifier. Remove any commas or semicolons.",
            )
        ]
    elif match := re.search(r"\s", value):
        pos = match.start() + 1
        errors = [issue("SPACE", f"Position {pos}: remove internal whitespace.", pos)]
    elif len(value) == 21 or re.match(r"^[A-Z0-9][0-9]{4,}", value) and len(value) >= 12:
        kind = "CIN"
        data, errors = check_cin(value, year)
    elif (
        len(value) == 8 or re.match(r"^[A-Z]{3}[-0-9]", value) or re.match(r"^[^-]{1,5}-", value)
    ):
        kind = "LLPIN"
        data, errors = check_llpin(value)
    else:
        errors = [
            issue(
                "UNKNOWN",
                f"Found {len(value)} characters. Expected a 21-character CIN or an LLPIN like AAA-1234.",
            )
        ]
    return {
        "line": line,
        "identifier": value,
        "kind": kind,
        "valid": not errors,
        "data": data,
        "errors": errors,
    }


def validate_batch(text, *, year=None, offset=0):
    year = year if year is not None else current_year()
    rows = [
        validate_line(raw, i, year)
        for i, raw in enumerate(LINES.split(text), offset + 1)
        if raw.strip()
    ]
    valid = sum(row["valid"] for row in rows)
    return {
        "results": rows,
        "summary": {"total": len(rows), "valid": valid, "invalid": len(rows) - valid},
    }
