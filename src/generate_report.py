import datetime
from fetch_github import main as fetch
from score_projects import score

def generate():
    repos = fetch()
    for r in repos:
        r["innovation_score"] = score(r)

    repos = sorted(repos, key=lambda x: x["innovation_score"], reverse=True)

    today = datetime.date.today().isoformat()
    filename = f"reports/report-{today}.md"

    with open(filename, "w") as f:
        f.write(f"# OSS Innovation Report – {today}\n\n")
        for r in repos[:15]:
            f.write(f"## {r['name']}\n")
            f.write(f"- ⭐ Stars: {r['stars']}\n")
            f.write(f"- 🍴 Forks: {r['forks']}\n")
            f.write(f"- 🧠 Language: {r['language']}\n")
            f.write(f"- 🔬 Topic: {r['topic']}\n")
            f.write(f"- 🚀 Innovation score: **{r['innovation_score']} / 10**\n\n")

if __name__ == "__main__":
    generate()

