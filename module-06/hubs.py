"""Video 6.4: find pages that show up for everything. Made-up search results, one list of page names per question."""
from collections import Counter


def hubs(results, share=0.25):
    """Pages that appear in more than this share of all searches."""
    seen = Counter(page for pages in results for page in set(pages))
    return {page: n for page, n in seen.most_common() if n > share * len(results)}


TOPICS = ["benefits", "travel", "it-help", "parking", "security", "payroll", "holidays", "onboarding"]
RESULTS = [[TOPICS[i % 8], TOPICS[(i * 3) % 8], *(["new-page-tuesday"] if i % 5 < 3 else [])] for i in range(1000)]

if __name__ == "__main__":
    for page, n in hubs(RESULTS).items():
        print(f"{page} appears in {n} of {len(RESULTS)} searches: ask a person to look at it")
