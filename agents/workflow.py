from typing import TypedDict
from langgraph.graph import StateGraph, END
from services.llm_service import generate_text

class ContentState(TypedDict, total=False):
    topic: str
    platform: str
    audience: str
    tone: str
    research: str
    caption: str
    hashtags: str
    strategy: str

def research_agent(state: ContentState):
    prompt = f"""Act as a social media trend researcher.
Topic: {state['topic']}
Platform: {state['platform']}
Audience: {state['audience']}
Provide 3 relevant content angles, likely audience questions, and keywords.
Do not claim access to live trend data. Clearly call these research suggestions."""
    research = generate_text(prompt, fallback=(
        f"Suggested angles for {state['topic']}: beginner tips, common mistakes, and a practical step-by-step guide. "
        f"Audience questions: what is it, why does it matter, and how can I start? "
        "Suggested keywords: beginner guide, practical tips, trending discussion. These are sample suggestions, not live trend results."
    ))
    return {"research": research}

def content_agent(state: ContentState):
    prompt = f"""Create one engaging {state['platform']} post.
Topic: {state['topic']}
Audience: {state['audience']}
Tone: {state['tone']}
Research notes: {state.get('research', '')}
Write a clear useful caption. Then on a new line write 5-8 relevant hashtags.
Avoid unsupported facts and avoid saying a post is guaranteed to go viral."""
    output = generate_text(prompt, fallback=(
        f"✨ Let's talk about {state['topic']}!\n\n"
        f"Here are three things to remember: start with the basics, stay consistent, and take one practical step today. "
        f"What is your biggest question about this topic? Share it in the comments!\n\n"
        "#LearnEveryDay #PracticalTips #Community #Growth #ContentIdeas"
    ))
    lines = output.splitlines()
    hashtag_lines = [line for line in lines if "#" in line]
    hashtags = " ".join(hashtag_lines) if hashtag_lines else "#ContentIdeas #Learning #Tips"
    caption = "\n".join(line for line in lines if line not in hashtag_lines).strip()
    return {"caption": caption, "hashtags": hashtags}

def strategy_agent(state: ContentState):
    prompt = f"""Give 3 practical ways to improve this social media post using this research.
Topic: {state['topic']}
Platform: {state['platform']}
Research: {state.get('research', '')}
Caption: {state.get('caption', '')}
Keep recommendations measurable. Do not invent performance data."""
    strategy = generate_text(prompt, fallback=(
        "1. Test a question-led opening against a tip-led opening.\n"
        "2. Use a clear call to action and track comments.\n"
        "3. Compare reach and engagement after publishing; reuse the better-performing format."
    ))
    return {"strategy": strategy}

def build_graph():
    graph = StateGraph(ContentState)
    graph.add_node("research", research_agent)
    graph.add_node("content", content_agent)
    graph.add_node("strategy", strategy_agent)
    graph.set_entry_point("research")
    graph.add_edge("research", "content")
    graph.add_edge("content", "strategy")
    graph.add_edge("strategy", END)
    return graph.compile()

workflow = build_graph()

def run_content_workflow(topic, platform, audience, tone):
    initial_state = {"topic": topic, "platform": platform, "audience": audience, "tone": tone}
    result = workflow.invoke(initial_state)
    return {
        "research": result.get("research", ""),
        "caption": result.get("caption", ""),
        "hashtags": result.get("hashtags", ""),
        "strategy": result.get("strategy", "")
    }
