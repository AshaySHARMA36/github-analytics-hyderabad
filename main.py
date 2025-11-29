import os
from dotenv import load_dotenv
import requests
import time
import csv
from datetime import datetime, timedelta

load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {"Authorization": f"Bearer {GITHUB_TOKEN}"}

LOCATION = "Hyderabad"
FOLLOWERS_MIN = 100
MIN_REPOS = 5
RECENT_YEARS = 2


def github_get(url, params=None):
    """Helper to handle GitHub API requests + rate limits."""
    while True:
        r = requests.get(url, headers=HEADERS, params=params)
        if r.status_code == 200:
            return r.json()
        elif r.status_code == 403:
            print("⏳ Rate limit hit. Sleeping 10 seconds...")
            time.sleep(10)
        else:
            print("Error:", r.status_code, r.text)
            time.sleep(2)


def search_users():
    """Step 1 — Search all Hyderabad users with followers >= 100"""
    print(f"\n🔍 Searching users in {LOCATION} with followers >= {FOLLOWERS_MIN}")
    users = []

    page = 1
    while True:
        q = f"location:{LOCATION} followers:>={FOLLOWERS_MIN}"
        url = "https://api.github.com/search/users"
        data = github_get(url, {"q": q, "per_page": 100, "page": page})
        batch = data.get("items", [])

        if not batch:
            break

        users.extend(batch)
        page += 1
        time.sleep(1)

    print(f"Found {len(users)} users from search API.")
    return users


def get_user_details(username):
    return github_get(f"https://api.github.com/users/{username}")


def get_user_repos(username):
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{username}/repos"
        data = github_get(url, {"per_page": 100, "page": page})
        if not data:
            break
        repos.extend(data)
        page += 1
        time.sleep(0.5)
    return repos


def is_active_recently(repos):
    cutoff = datetime.utcnow() - timedelta(days=365 * RECENT_YEARS)

    for r in repos:
        p = r.get("pushed_at")
        if not p:
            continue

        try:
            # Parse GitHub timestamps
            dt = datetime.fromisoformat(p.replace("Z", "+00:00"))

            # Make both naive (remove timezone)
            dt = dt.replace(tzinfo=None)

            if dt >= cutoff:
                return True
        except:
            continue

    return False



def scrape_hyderabad():
    candidates = search_users()

    users_csv = "users.csv"
    repos_csv = "repositories.csv"

    user_rows = []
    repo_rows = []

    print("\n📥 Fetching full profiles and repos...\n")

    for idx, u in enumerate(candidates, 1):
        login = u["login"]

        # Fetch profile
        user = get_user_details(login)
        repos = get_user_repos(login)

        print(f"[{idx}] -- Fetching repos for {login}")

        # Apply filters
        if user.get("public_repos", 0) < MIN_REPOS:
            continue
        if not is_active_recently(repos):
            continue

        # Save user row
        user_rows.append({
            "login": user["login"],
            "name": user.get("name"),
            "company": user.get("company"),
            "location": user.get("location"),
            "email": user.get("email"),
            "bio": user.get("bio"),
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"],
            "created_at": user["created_at"],
            "hireable": user.get("hireable"),
        })

        # Save repo rows
        for r in repos:
            repo_rows.append({
                "login": login,
                "name": r["name"],
                "language": r["language"],
                "stargazers_count": r["stargazers_count"],
                "forks_count": r["forks_count"],
                "created_at": r["created_at"],
                "pushed_at": r["pushed_at"],
                "license_name": (r.get("license") or {}).get("name"),
                "has_projects": r.get("has_projects"),
                "has_wiki": r.get("has_wiki"),
            })

        time.sleep(0.5)

    print(f"\nScraped information from {len(user_rows)} users.")

    # Write CSVs
    print("💾 Saving users.csv and repositories.csv...")

    with open(users_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=user_rows[0].keys())
        writer.writeheader()
        writer.writerows(user_rows)

    with open(repos_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=repo_rows[0].keys())
        writer.writeheader()
        writer.writerows(repo_rows)

    print("✅ Done! CSVs saved.")


if __name__ == "__main__":
    scrape_hyderabad()
