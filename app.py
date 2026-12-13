import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from database import init_db, save_post, get_posts, update_post_status, save_metrics, get_metrics
from agents.workflow import run_content_workflow

st.set_page_config(page_title="AutoViralAI", page_icon="🚀", layout="wide")
init_db()

st.title("🚀 AutoViralAI")
st.caption("Research trends • Create content • Schedule posts • Measure engagement • Improve strategy")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Go to", ["Dashboard", "Create Content", "Schedule & Publish", "Analytics", "How it works"])
    st.divider()
    st.caption("AI: Groq (optional). Without an API key, demo mode is used.")

if page == "Dashboard":
    posts = get_posts()
    metrics = get_metrics()
    c1, c2, c3 = st.columns(3)
    c1.metric("Content packages", len(posts))
    c2.metric("Scheduled", sum(p["status"] == "Scheduled" for p in posts))
    c3.metric("Published", sum(p["status"] == "Published" for p in posts))
    st.subheader("Recent content")
    if posts:
        st.dataframe(pd.DataFrame(posts)[["id", "topic", "platform", "status", "scheduled_at", "created_at"]], use_container_width=True)
    else:
        st.info("No content yet. Open **Create Content** to generate your first post.")

elif page == "Create Content":
    st.subheader("Create a content package")
    with st.form("create_form"):
        topic = st.text_input("Enter a topic", placeholder="Example: Healthy habits for students")
        platform = st.selectbox("Social media platform", ["Instagram", "LinkedIn", "Facebook", "X"])
        audience = st.text_input("Target audience", "College students")
        tone = st.selectbox("Writing tone", ["Friendly", "Professional", "Informative", "Funny"])
        submitted = st.form_submit_button("Research and generate content", type="primary")
    if submitted:
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Coordinator is running the research, content and strategy agents..."):
                result = run_content_workflow(topic.strip(), platform, audience, tone)
            post_id = save_post(
                topic=topic.strip(), platform=platform, audience=audience, tone=tone,
                trend_research=result["research"], caption=result["caption"],
                hashtags=result["hashtags"], strategy=result["strategy"]
            )
            st.success(f"Content created successfully! Post ID: {post_id}")
            st.markdown("#### Trend research")
            st.write(result["research"])
            st.markdown("#### Generated post")
            st.write(result["caption"])
            st.markdown("#### Hashtags")
            st.write(result["hashtags"])
            st.markdown("#### Strategy recommendation")
            st.write(result["strategy"])
            st.info("Your content is saved as Draft. Review it before scheduling.")

elif page == "Schedule & Publish":
    st.subheader("Review, schedule and publish")
    posts = get_posts()
    if not posts:
        st.info("Create content first.")
    else:
        for post in posts:
            with st.expander(f'#{post["id"]} · {post["topic"]} · {post["status"]}'):
                st.write(f'**Platform:** {post["platform"]}  |  **Audience:** {post["audience"]}')
                st.write(post["caption"])
                st.write(post["hashtags"])
                st.caption("Research: " + post["trend_research"])
                if post["status"] == "Draft":
                    with st.form(f'schedule_{post["id"]}'):
                        scheduled = st.datetime_input("Choose publication date and time", value=datetime.now())
                        schedule_clicked = st.form_submit_button("Approve and schedule")
                    if schedule_clicked:
                        if scheduled <= datetime.now():
                            st.error("Choose a future date and time.")
                        else:
                            update_post_status(post["id"], "Scheduled", scheduled.isoformat())
                            st.success("Post scheduled in the local project database.")
                            st.rerun()
                elif post["status"] == "Scheduled":
                    st.write("Scheduled for:", post["scheduled_at"])
                    if st.button("Publish now (demo)", key=f'publish_{post["id"]}'):
                        update_post_status(post["id"], "Published", post["scheduled_at"])
                        # Demo metrics are placeholders; replace with platform API metrics after connecting an account.
                        save_metrics(post["id"], likes=12, comments=3, shares=2, reach=180)
                        st.success("Marked as published in demo mode. No social network was contacted.")
                        st.rerun()
                else:
                    st.success("Published (demo record).")

elif page == "Analytics":
    st.subheader("Engagement analytics")
    metrics = get_metrics()
    if not metrics:
        st.info("No analytics yet. Publish a post using the demo workflow.")
    else:
        df = pd.DataFrame(metrics)
        total_likes = int(df["likes"].sum())
        total_comments = int(df["comments"].sum())
        total_shares = int(df["shares"].sum())
        total_reach = int(df["reach"].sum())
        a, b, c, d = st.columns(4)
        a.metric("Likes", total_likes)
        b.metric("Comments", total_comments)
        c.metric("Shares", total_shares)
        d.metric("Reach", total_reach)
        st.dataframe(df, use_container_width=True)
        fig, ax = plt.subplots()
        df.set_index("topic")[["likes", "comments", "shares"]].plot(kind="bar", ax=ax)
        ax.set_ylabel("Engagement")
        ax.set_title("Engagement by post")
        plt.xticks(rotation=25, ha="right")
        st.pyplot(fig)
        st.markdown("#### Strategy feedback")
        st.write("Use the posts with stronger engagement as examples for your next content generation. Current demo metrics are sample values, not live platform analytics.")

else:
    st.subheader("How the multi-agent workflow works")
    st.markdown("""
    1. **Coordinator Agent** receives the topic and selected audience/platform.
    2. **Trend Research Agent** prepares trend angles and audience interests.
    3. **Content Creation Agent** writes a platform-appropriate caption and hashtags.
    4. **Strategy Agent** recommends improvements using the topic and research.
    5. **Scheduling module** saves an approved publication time.
    6. **Analytics module** stores engagement metrics and displays a dashboard.

    **Important:** This starter project stores scheduled/published status locally. The “Publish now (demo)” button does not post to Instagram, LinkedIn, Facebook or X. Real publishing and live analytics require each platform's approved API, app review where applicable, and account authorization.
    """)
    st.code("app.py → agents/workflow.py → services/llm_service.py → database.py", language="text")
