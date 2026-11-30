import re
import unicodedata

from rapidfuzz import fuzz


def normalize_name(value: str | None) -> str:

    if not value:
        return ""

    value = unicodedata.normalize(
        "NFKC", value
    ).casefold()

    value = re.sub(
        r"\b(mr|mrs|ms|dr|shri|smt)\b\.?",
        "",
        value
    )

    value = re.sub(
        r"[^\w\s]",
        " ",
        value
    )

    return " ".join(value.split())


def compare_identity(
    first: dict,
    second: dict
) -> dict:

    name_a = normalize_name(
        first.get("full_name")
    )

    name_b = normalize_name(
        second.get("full_name")
    )

    company_a = normalize_name(
        first.get("company_name")
    )

    company_b = normalize_name(
        second.get("company_name")
    )

    role_a = normalize_name(
        first.get("role")
    )

    role_b = normalize_name(
        second.get("role")
    )

    factors = []
    conflicts = []

    if not name_a or not name_b:

        return {
            "confidence": None,
            "status": "unverified",
            "matching_factors": [],
            "conflicting_factors": [],
            "merge_allowed": False,
            "requires_manual_review": True
        }

    name_similarity = (
        fuzz.ratio(name_a, name_b) / 100
    )

    score = name_similarity * 0.60

    if name_a == name_b:
        factors.append("Exact normalized name")

    elif name_similarity >= 0.85:
        factors.append("Similar normalized name")

    if company_a and company_b:

        if company_a == company_b:

            score += 0.25
            factors.append("Matching company")

        else:

            conflicts.append("Different company")

    if role_a and role_b:

        if role_a == role_b:

            score += 0.15
            factors.append("Matching professional role")

        else:

            conflicts.append("Different professional role")

    if conflicts:
        score = min(score, 0.59)

    score = round(score, 4)

    if score >= 0.95 and not conflicts:
        status = "probable"

    elif score >= 0.75 and not conflicts:
        status = "probable"

    elif score >= 0.50:
        status = "ambiguous"

    else:
        status = "unverified"

    return {
        "confidence": score,
        "status": status,
        "matching_factors": factors,
        "conflicting_factors": conflicts,
        "merge_allowed": False,
        "requires_manual_review": True
    }
