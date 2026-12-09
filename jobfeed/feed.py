"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from fastapi.middleware.cors import CORSMiddleware
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    """"issue 1: city_aliases take lower case words, but originally cities are passed without checking it"""
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    """Issue 2: The original code was returning the last number from the input which would 
    be the higher range of experience """
    return min(map(int, nums)) if nums else None
    #return int(nums[-1]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        company=j.get("company","").strip().lower()
        title=j.get("title","").strip().lower()
        city=j.get("city","").strip().lower()
        url=j.get("url","").strip()
        key=(company, title, city)
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out
    """Issue 3: the original code was not properly normalizing the values, 
    which led to duplicates not being removed correctly. """
    #     k = (j["company"], j["title"], j["city"])
    #     if k not in seen:
    #         seen.add(k)
    #         out.append(j)
    # return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]





''' Track :BACKEND , I have added a search function that filters jobs based on city,role and eligibility. 
I have exposed that function as an API endpoint at : /jobs'''

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role and fresher eligibility."""

    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    if city:
        city = normalize_city(city).casefold()
        results = [
            j for j in results
            if j["city"].casefold() == city
        ]

    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            j for j in results
            if query in j["title"].casefold()
        ]

    return sorted(
        results,
        key=lambda j: j.get("posted_at", ""),
        reverse=True
    )

from fastapi import FastAPI, Query


app = FastAPI(title="Job Feed API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://job-feed-starter-frontend.vercel.app"],  # Development only
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Job Feed API!",
        "instructions": "Add query parameters to the /jobs endpoint to filter job listings.",
        "examples": {
            "all_fresher_jobs": "/jobs?fresher_only=true",
            "jobs_in_pune": "/jobs?city=Pune",
            "search_analyst": "/jobs?q=analyst",
            "pune_analyst_jobs": "/jobs?city=Pune&q=analyst"
        },
        "documentation": "/docs"
    }


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    jobs = load("data/jobs.json")

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "count": len(results),
        "jobs": results
    }
