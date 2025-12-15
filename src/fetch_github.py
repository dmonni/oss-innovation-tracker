import requests
import datetime
import yaml

GITHUB_API = "https://api.github.com/search/repositories"

def load_config():
    with open("config/topics.yaml") as f:
        return yaml.safe_load(f)

def fetch_repos(topic, min_stars, days):
    date = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    query = f"topic:{topic} stars:>{min_stars} pushed:>{date}"
    params = {"q": query, "sort": "stars", "order": "desc"}
    headers = {"Accept": "application/vnd.github+json"}

    r = requests.get(GITHUB_API, params=params, headers=headers)
    r.raise_for_status()
    return r.json()["items"]

def main():
    cfg = load_config()
    all_repos = []

    for topic in cfg["topics"]:
        repos = fetch_repos(topic, cfg["min_stars"], cfg["days_activity"])
        for r in repos:
            all_repos.append({
                "name": r["full_name"],
                "stars": r["stargazers_count"],
                "forks": r["forks_count"],
                "language": r["language"],
                "topic": topic,
                "updated_at": r["updated_at"]
            })

    return all_repos

if __name__ == "__main__":
    print(main())

