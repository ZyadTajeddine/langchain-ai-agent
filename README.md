# Personal AI Assistant

**Status: Early prototype under active development.**

## Project Overview

A personal AI assistant for planning my master's studies at EPFL, managing my internship search, and reducing time spent on routine tasks. The goal is to keep degree planning and application follow-up in one place.

The current prototype streams a chat response through OpenRouter and registers a currency-conversion tool with fixed exchange rates. [Agent implementation](main.py)

## Planned Capabilities

| Capability | Planned scope |
| --- | --- |
| EPFL course selection | Compare courses by prerequisites, degree requirements, and academic interests. |
| ECTS and graduation tracking | Track earned and planned credits against graduation requirements. |
| Internship discovery | Identify opportunities that match my profile and career interests. |
| Internship applications | Help prepare application materials and track submissions, statuses, and follow-ups. |
| Task automation | Automate recurring academic, professional, and personal tasks. |

## Technical Stack

| Layer | Technology |
| --- | --- |
| Runtime and dependencies | Python 3.12+, uv |
| Agent and local development | LangChain, LangGraph CLI |
| Model access | OpenRouter via `langchain-openrouter` |
| Local configuration | `python-dotenv` |

[Project configuration](pyproject.toml) · [Graph configuration](langgraph.json)

## Development Roadmap

1. Build the EPFL course planning and credit-tracking workflow.
2. Add internship matching, application drafting, and status tracking.
3. Add task automation for recurring workflows.
