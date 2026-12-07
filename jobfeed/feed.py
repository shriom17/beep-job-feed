"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    if not isinstance(city, str):
        return ""
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not isinstance(experience, str):
        return None
    e = experience.casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    if not nums:
        return None
    years = float(nums[0])
    return int(years) if years.is_integer() else years


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def _clean_url(url):
    if not isinstance(url, str) or not url.strip():
        return ""
    raw_url = url.strip()
    try:
        parts = urlsplit(raw_url)
    except ValueError:
        return raw_url.casefold()
    query = sorted(
        (k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if not k.casefold().startswith("utm_")
    )
    return urlunsplit((parts.scheme.casefold(), parts.netloc.casefold(),
                       parts.path.rstrip("/"), urlencode(query), ""))


def dedupe(jobs):
    """Remove duplicate posts using case-insensitive fields and clean URLs."""
    seen, out = set(), []
    for j in jobs:
        k = (str(j.get("company") or "").strip().casefold(),
             str(j.get("title") or "").strip().casefold(),
             normalize_city(j.get("city")).casefold(),
             _clean_url(j.get("url", "")))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city")))
            for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter job posts by normalized city, title substring and fresher status."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)
    ]
    if isinstance(city, str) and city.strip():
        target_city = normalize_city(city).casefold()
        results = [j for j in results if normalize_city(j["city"]).casefold() == target_city]
    if isinstance(role_contains, str) and role_contains.strip():
        needle = role_contains.strip().casefold()
        results = [
            j for j in results
            if needle in str(j.get("title") or "").casefold()
        ]
    return sorted(
        results,
        key=lambda j: str(j.get("posted_on") or ""),
        reverse=True,
    )
