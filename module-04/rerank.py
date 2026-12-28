"""Video 4.1: re-rank the OWASP Top 10 for one system, with four questions.

The scores are a simple teaching rule, not part of OWASP. Change the systems below to your own.
"""
OWASP_2026 = ["Prompt Injection", "Sensitive Information Disclosure", "Excessive Agency", "Supply Chain",
              "Data and Model Poisoning", "Unbounded Consumption", "Misinformation", "Hidden Context Exposure",
              "Vector and Embedding Weaknesses", "Improper Output Handling"]

# A "yes" moves these risks up.
QUESTIONS = {
    "can_act": ["Excessive Agency"],
    "reads_outside_text": ["Prompt Injection"],
    "searches_private_documents": ["Sensitive Information Disclosure", "Vector and Embedding Weaknesses"],
    "open_to_the_public": ["Unbounded Consumption"],
}


def rerank(**answers):
    assert set(answers) == set(QUESTIONS), "answer all four questions"
    up = {risk for question, risks in QUESTIONS.items() if answers[question] for risk in risks}
    return sorted(OWASP_2026, key=lambda risk: risk not in up)      # same order inside each group


if __name__ == "__main__":
    systems = {
        "Public chat, no tools": dict(can_act=False, reads_outside_text=False, searches_private_documents=False, open_to_the_public=True),
        "Agent that sends email and refunds": dict(can_act=True, reads_outside_text=True, searches_private_documents=False, open_to_the_public=False),
        "Internal document search": dict(can_act=False, reads_outside_text=False, searches_private_documents=True, open_to_the_public=False),
    }
    for name, answers in systems.items():
        print(name)
        for risk in rerank(**answers)[:3]:
            print(f"   LLM{OWASP_2026.index(risk) + 1:02d}:2026  {risk}")
    assert rerank(**systems["Public chat, no tools"])[0] == "Unbounded Consumption"
