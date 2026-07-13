from crewai import Agent, Task

from agents import build_agents


def build_tasks(
    youtube_analyst: Agent | None = None,
    news_correspondent: Agent | None = None,
    delta_analyst: Agent | None = None,
) -> tuple[Task, Task, Task]:
    if not all([youtube_analyst, news_correspondent, delta_analyst]):
        youtube_analyst, news_correspondent, delta_analyst = build_agents()

    youtube_task = Task(
        description=(
            "Use the Fetch YouTube Trends tool to get the top 10 trending videos. "
            "Return a numbered list with title, channel, and view count for each video."
        ),
        expected_output=(
            "A numbered list of exactly 10 trending YouTube videos with titles, "
            "channels, and view counts."
        ),
        agent=youtube_analyst,
    )

    news_task = Task(
        description=(
            "Use the Fetch India News tool to get 10 recent India-related headlines. "
            "Return a numbered list with headline and publisher for each item."
        ),
        expected_output=(
            "A numbered list of exactly 10 news headlines with their publishers."
        ),
        agent=news_correspondent,
    )

    delta_task = Task(
        description=(
            "You are given two datasets:\n"
            "1) Top 10 trending YouTube videos\n"
            "2) Top 10 India-related news headlines\n\n"
            "For each news headline, decide whether any trending video clearly covers "
            "the same topic, event, person, or story.\n\n"
            "Produce a delta report with these sections:\n"
            "- **Matched topics**: news headlines that DO have related trending videos "
            "(explain the match briefly)\n"
            "- **Delta (uncovered news)**: news headlines with NO related trending video "
            "(this is the main insight)\n"
            "- **Video-only trends**: trending videos with no matching news headline\n"
            "- **Summary**: 3-5 bullet points on what the delta means for content strategy"
        ),
        expected_output=(
            "A Markdown report with Matched topics, Delta (uncovered news), "
            "Video-only trends, and Summary sections."
        ),
        agent=delta_analyst,
        context=[youtube_task, news_task],
    )

    return youtube_task, news_task, delta_task
