# Become an AI Security Engineer

Code, templates and exercises for the video course on
[The AI Threat Index](https://www.youtube.com/@theaithreatindex).

This is a hands-on AI security engineering tutorial. Watch it with full transcripts on
[shantoroy.com](https://shantoroy.com/resources/course/), or as a
[YouTube playlist](https://www.youtube.com/playlist?list=PLRaWDSRjzOcc).

Each module has its own folder. New folders appear as the modules are published.

| Module | Topic | Files |
|---|---|---|
| 1 | Introduction to AI Security Engineering | [module-01](module-01/) |
| 2 | AI, ML, LLM & Generative AI Fundamentals | [module-02](module-02/) |
| 3 | LLM Architecture & Application Security | [module-03](module-03/) |
| 4 | AI Threat Landscape & OWASP LLM Top 10 (2026) | [module-04](module-04/) |
| 5 | Prompt Injection, Jailbreaks & Adversarial Attacks | [module-05](module-05/) |
| 6 | RAG Security & Vector Database Security | [module-06](module-06/) |
| 7 | Agentic AI Security | [module-07](module-07/) |
| 8 | Model Context Protocol (MCP) Security | [module-08](module-08/) |

## Set up

You need Python 3.11 or newer. Video 1.6 walks through the full lab, including Docker and Ollama.

```bash
git clone https://github.com/shantoroy/ai-security-engineer-course.git
cd ai-security-engineer-course
python3 -m venv ai-lab
source ai-lab/bin/activate        # Windows: ai-lab\Scripts\activate
pip install -r requirements.txt
```

## Lab rules

- Use made-up data only. No real secrets, no real customer data.
- Keep every service on localhost.
- Attack only systems you own or have written permission to test.
- Download only from official sources.
- Reset often, so you start from a clean state.

The examples are small on purpose, so one idea is easy to see. They are for learning, not for production.

## License

Code is under the [MIT License](LICENSE). The videos are not covered by it.

By [Shanto Roy](https://shantoroy.com)
