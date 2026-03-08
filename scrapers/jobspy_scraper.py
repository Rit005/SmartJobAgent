from jobspy import scrape_jobs


def scrape_jobspy(role, preferred_location, remote_only):
    try:
        jobs_df = scrape_jobs(
            site_name=["indeed"],
            search_term=role,
            location=preferred_location or "India",
            results_wanted=50,
            hours_old=168,
            country_indeed="India"
        )

        jobs = []

        for _, row in jobs_df.iterrows():
            jobs.append({
                "job_title": row.get("title", ""),
                "company": row.get("company", ""),
                "location": row.get("location", ""),
                "description": row.get("description", ""),
                "apply_link": row.get("job_url", ""),
                "source": row.get("site", "Indeed")
            })

        return jobs

    except Exception as e:
        print("JobSpy Error:", e)
        return []