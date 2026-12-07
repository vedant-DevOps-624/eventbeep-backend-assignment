"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    fresh = [j for j in jobs if is_fresher(j)]
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(fresh)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    # Step 1: Filter fresher jobs before deduplication
    if fresher_only:
        filtered_jobs = [j for j in jobs if is_fresher(j)]
    else:
        filtered_jobs = list(jobs)

    # Step 2: Remove duplicates and normalize city names
    results = [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(filtered_jobs)
    ]

    # Step 3: Filter by city if provided
    if city and city.strip():
        target_city = normalize_city(city).lower()
        results = [
            j for j in results
            if j["city"].lower() == target_city
        ]

    # Step 4: Search by job title if provided
    if role_contains and role_contains.strip():
        query = role_contains.strip().lower()
        results = [
            j for j in results
            if query in j["title"].lower()
        ]

    # Step 5: Sort newest jobs first
    results.sort(
        key=lambda j: j.get("posted_on", ""),
        reverse=True
    )

    return results
