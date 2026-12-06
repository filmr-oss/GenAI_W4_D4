# Week 4 Day 4: Two-Agent Crew for a Tech Newsletter

Two AI agents work in a line:
1. **Researcher** searches the web (with `SerperDevTool`) for today's top 3 tech stories.
2. **Writer** has no search tool. It turns the research into a newsletter of exactly 5 lines.

## How it works
- Tasks run in order: `Process.sequential`.
- The Writer's task has `context=[find]`, which hands the Researcher's result to the Writer.
- The Writer's output must be 5 lines: a title, three stories, and a line on why they matter.

## How to run
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # add your OpenAI key and your Serper key (serper.dev)
python news_crew.py
```
Keys stay in `.env`, which is not uploaded to GitHub.

## What I learned
In a sequential crew the second task does not see the first one's output by itself. You hand it over with `context`.
