def score(repo):
    score = 0

    if repo["stars"] > 5000:
        score += 3
    elif repo["stars"] > 1000:
        score += 2
    else:
        score += 1

    if repo["forks"] > 500:
        score += 2
    elif repo["forks"] > 100:
        score += 1

    if repo["language"] in ["Rust", "Go", "C++"]:
        score += 2

    if repo["topic"] in ["ai", "llm", "security"]:
        score += 3

    return min(score, 10)

