from jobfeed.feed import dedupe, is_fresher, min_years, normalize_city, search


def test_min_years_and_fresher_ranges():
    cases = {
        "Fresher": 0,
        "iNteRnShiP": 0,
        "0-2 yrs": 0,
        "1-3 years": 1,
        "2-5 years": 2,
        "0 or 1 years": 0,
    }
    for experience, expected in cases.items():
        assert min_years(experience) == expected
        assert is_fresher({"experience": experience}) is (expected <= 1)

    assert min_years(None) is None
    assert min_years("experience not specified") is None
    assert not is_fresher({})


def test_city_aliases_are_case_insensitive():
    aliases = {
        "Bangalore": "Bengaluru",
        "GURGAON": "Gurugram",
        "Delhi": "New Delhi",
        "nAvI mUmBaI": "Mumbai",
    }
    for city, expected in aliases.items():
        assert normalize_city(city) == expected
    assert normalize_city(None) == ""


def test_dedupe_normalizes_fields_and_equivalent_urls():
    jobs = [
        {
            "company": "Acme Labs",
            "title": "Data Analyst",
            "city": "Bangalore",
            "url": "HTTPS://JOBS.EXAMPLE.COM/roles/?b=2&utm_source=feed&a=1#top",
        },
        {
            "company": "acme labs",
            "title": "DATA ANALYST",
            "city": "Bengaluru",
            "url": "https://jobs.example.com/roles?a=1&b=2&utm_medium=email#details",
        },
    ]

    assert len(dedupe(jobs)) == 1


def test_search_filters_and_sorts_with_optional_fields():
    jobs = [
        {
            "title": "Data Analyst",
            "company": "Acme",
            "city": "Pune",
            "experience": "1-3 years",
            "posted_on": "2026-04-01",
            "url": "https://example.com/analyst",
        },
        {
            "title": "Senior Analyst",
            "company": "Acme",
            "city": "PUNE",
            "experience": "2-5 years",
            "posted_on": "2026-05-01",
            "url": "https://example.com/senior",
        },
        {
            "title": "Analyst Intern",
            "company": "Beta",
            "city": "Pune",
            "experience": "Internship",
            "posted_on": "2026-03-01",
            "url": "https://example.com/intern",
        },
        {"company": "Gamma", "experience": None},
    ]

    fresh_results = search(jobs, city="pune", role_contains="ANALYST")
    assert [job["title"] for job in fresh_results] == [
        "Data Analyst",
        "Analyst Intern",
    ]

    all_results = search(
        jobs, city="PUNE", role_contains=" analyst ", fresher_only=False
    )
    assert [job["title"] for job in all_results] == [
        "Senior Analyst",
        "Data Analyst",
        "Analyst Intern",
    ]

    assert len(search(jobs, role_contains="   ")) == 2
