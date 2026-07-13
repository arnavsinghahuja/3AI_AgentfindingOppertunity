import os
from dotenv import load_dotenv
from crewai import Crew ,Process,LLM
import sys

from agents import build_agents
from tasks import build_tasks

load_dotenv()

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def run_analysis_pipeline():
    youtube_analyst, news_correspondent, delta_analyst = build_agents()
    youtube_task, news_task, delta_task = build_tasks(
        youtube_analyst, news_correspondent, delta_analyst
    )

    trend_crew = Crew(
        agents=[youtube_analyst, news_correspondent, delta_analyst],
        tasks=[youtube_task, news_task, delta_task],
        process=Process.sequential,
        verbose=True,
    )

    print("\nStarting multi-agent pipeline (CrewAI + Gemini)...")
    return trend_crew.kickoff()


if __name__ == "__main__":
    report = run_analysis_pipeline()
    print("\n================== FINAL REPORT ==================\n")
    print(report)
