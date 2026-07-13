import os

from dotenv import load_dotenv
from crewai import Agent, LLM, Process

from tools.youtube_tool import fetch_top_trending_videos
from tools.news_tool import fetch_trending_india_news

load_dotenv()


def get_llm() -> LLM:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from .env")

    return LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key,
        temperature=0.2,
    )


def build_agents(llm: LLM | None = None) -> tuple[Agent, Agent, Agent]:
    llm = llm or get_llm()

    youtube_analyst = Agent(
        role="YouTube Trend Analyst",
        goal="Fetch and summarize the top 10 trending YouTube videos right now.",
        backstory=(
            "You are a digital media specialist who tracks viral video trends "
            "and presents them in a clean, numbered list."
        ),
        tools=[fetch_top_trending_videos],
        llm=llm,
        verbose=True,
    )

    news_correspondent = Agent(
        role="Indian News Correspondent",
        goal="Fetch and summarize 10 recent news headlines related to India.",
        backstory=(
            "You are an experienced journalist who monitors global headlines "
            "with a focus on India and current affairs."
        ),
        tools=[fetch_trending_india_news],
        llm=llm,
        verbose=True,
    )

    delta_analyst = Agent(
        role="Cross-Media Delta Analyst",
        goal=(
            "Compare YouTube trending videos against news headlines and identify "
            "news topics that do NOT have related video coverage."
        ),
        backstory=(
            "You are a media strategist skilled at spotting gaps between what "
            "people read in the news and what they watch on YouTube."
        ),
        llm=llm,
        verbose=True,
    )

    return youtube_analyst, news_correspondent, delta_analyst




#222
# import os

# from dotenv import load_dotenv
# from crewai import Agent, LLM

# from tools.youtube_tool import fetch_top_trending_videos
# from tools.news_tool import fetch_trending_india_news

# load_dotenv()


# def get_llm() -> LLM:
#     api_key = os.environ.get("GEMINI_API_KEY")
#     if not api_key:
#         raise ValueError("GEMINI_API_KEY is missing from .env")

#     # Gemini 3.5 Flash (GA since May 2026) — tuned for agentic/tool-calling
#     # workloads, which fits this project well. Still free-tier eligible.
#     # If your installed litellm/crewai predates 3.5's release and this errors
#     # out, fall back to "gemini/gemini-3-flash" (established since Dec 2025)
#     # or "gemini/gemini-2.5-flash" (what this was before).
#     return LLM(
#         model="gemini/gemini-3.5-flash",
#         api_key=api_key,
#         temperature=0.2,
#     )


# def build_agents(llm: LLM | None = None) -> tuple[Agent, Agent, Agent]:
#     llm = llm or get_llm()

#     youtube_analyst = Agent(
#         role="YouTube Trend Analyst",
#         goal="Fetch and summarize the top 10 trending YouTube videos right now.",
#         backstory=(
#             "You are a digital media specialist who tracks viral video trends "
#             "and presents them in a clean, numbered list."
#         ),
#         tools=[fetch_top_trending_videos],
#         llm=llm,
#         # Explicitly pin the tool-calling model to Gemini too. CrewAI can otherwise
#         # fall back to a default (OpenAI) model for the function-calling step even
#         # when `llm=` is set, which is the classic cause of a stray OpenAI 401.
#         function_calling_llm=llm,
#         verbose=True,
#     )

#     news_correspondent = Agent(
#         role="Indian News Correspondent",
#         goal="Fetch and summarize 10 recent news headlines related to India.",
#         backstory=(
#             "You are an experienced journalist who monitors global headlines "
#             "with a focus on India and current affairs."
#         ),
#         tools=[fetch_trending_india_news],
#         llm=llm,
#         function_calling_llm=llm,
#         verbose=True,
#     )

#     delta_analyst = Agent(
#         role="Cross-Media Delta Analyst",
#         goal=(
#             "Compare YouTube trending videos against news headlines and identify "
#             "news topics that do NOT have related video coverage."
#         ),
#         backstory=(
#             "You are a media strategist skilled at spotting gaps between what "
#             "people read in the news and what they watch on YouTube."
#         ),
#         llm=llm,
#         verbose=True,
#     )

#     return youtube_analyst, news_correspondent, delta_analyst