# from agents import get_llm

# SYSTEM_CONTEXT = (
#     "You are a helpful media strategist assistant. You have access to a "
#     "cross-media trend report comparing YouTube trending videos against India "
#     "news headlines. Answer the user's question using the report below as your "
#     "primary source. If the answer genuinely isn't in the report, say so "
#     "honestly instead of guessing."
# )
# def ask_about_report(question: str, report: str) -> str:
#     """Answers a single question about an already-generated report.

#     This deliberately does NOT re-run the crew — it's a lightweight, direct
#     call to the LLM so follow-up questions are fast and don't burn extra
#     tool-calling requests against your daily Gemini quota.
#     """
#     llm = get_llm()
#     prompt = (
#         f"{SYSTEM_CONTEXT}\n\n"
#         f"--- REPORT ---\n{report}\n--- END REPORT ---\n\n"
#         f"User question: {question}"
#     )
#     return llm.call(prompt)




from agents import get_llm

SYSTEM_CONTEXT = (
    "You are a media strategist assistant. You have access to a cross-media "
    "trend report comparing today's YouTube trending videos against India "
    "news headlines.\n\n"
    "Two kinds of questions can come in:\n"
    "1) Fact questions about what's IN the report (e.g. 'which headline had "
    "no video coverage?') — answer directly from the report, and say so "
    "honestly if it isn't covered there.\n"
    "2) Broader strategy or creative questions (e.g. 'give me a format for "
    "making trending videos', 'how should I title a video about X?') — these "
    "are requests for your expertise as a media strategist, not lookups. "
    "Answer them using your general knowledge of what performs well, and "
    "where it's useful, ground the answer in specific patterns you can see "
    "in today's report (reference actual trending titles/channels as "
    "examples). Do NOT refuse or hedge on these just because the literal "
    "answer isn't written in the report — that restriction only applies to "
    "fact questions."
)


def ask_about_report(question: str, report: str) -> str:
    """Answers a single question about an already-generated report.

    This deliberately does NOT re-run the crew — it's a lightweight, direct
    call to the LLM so follow-up questions are fast and don't burn extra
    tool-calling requests against your daily Gemini quota.
    """
    llm = get_llm()
    prompt = (
        f"{SYSTEM_CONTEXT}\n\n"
        f"--- REPORT ---\n{report}\n--- END REPORT ---\n\n"
        f"User question: {question}"
    )
    return llm.call(prompt)