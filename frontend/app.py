import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import os

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AutoCorp AI Elite",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020617 0%, #0f172a 45%, #111827 100%);
    color: white;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    padding: 35px;
    border-radius: 28px;
    background: linear-gradient(135deg, rgba(37,99,235,0.35), rgba(147,51,234,0.25));
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 20px 70px rgba(0,0,0,0.35);
}
.hero-title {
    font-size: 54px;
    font-weight: 900;
    color: white;
}
.hero-subtitle {
    font-size: 20px;
    color: #cbd5e1;
}
.glass-card {
    padding: 22px;
    border-radius: 22px;
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 16px 55px rgba(0,0,0,0.25);
}
.small-label {
    color: #94a3b8;
    font-size: 14px;
}
.big-number {
    font-size: 34px;
    font-weight: 800;
    color: white;
}
.pill {
    display: inline-block;
    padding: 8px 14px;
    border-radius: 999px;
    margin-right: 8px;
    background: rgba(59,130,246,0.2);
    color: #bfdbfe;
    border: 1px solid rgba(59,130,246,0.35);
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


def get_health():
    try:
        r = requests.get(f"{API_URL}/health", timeout=5)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass

    return {
        "status": "offline",
        "llm_enabled": False
    }


health = get_health()

with st.sidebar:
    st.markdown("## 🤖 AutoCorp AI Elite")
    st.caption("Real AI + Autonomy + Memory + Infra")

    if health.get("status") == "healthy":
        st.success("Backend Online")
    else:
        st.error("Backend Offline")

    if health.get("llm_enabled"):
        st.success("Ollama LLM Online")
    else:
        st.warning("Ollama Offline / Fallback Mode")

    st.divider()
    st.markdown("### Elite Features")
    st.write("✅ Ollama LLM agents")
    st.write("✅ Autonomous tool selection")
    st.write("✅ Verifier + retry loop")
    st.write("✅ Vector memory")
    st.write("✅ Execution timeline")
    st.write("✅ Analytics dashboard")
    st.write("✅ Report generation")

    st.divider()
    mode = st.selectbox(
        "Workflow Type",
        ["Startup Launch", "Sales Campaign", "Investor Report", "Product Strategy", "Market Research"]
    )

    st.slider("Autonomy Level", 1, 10, 9)


st.markdown("""
<div class="hero">
    <div class="hero-title">🤖 AutoCorp AI Elite</div>
    <div class="hero-subtitle">
        Autonomous multi-agent AI platform with real LLM planning, tool execution,
        vector memory, verification loops, business analytics, and deployment-ready architecture.
    </div>
    <br>
    <span class="pill">Real LLM</span>
    <span class="pill">Agentic AI</span>
    <span class="pill">Vector Memory</span>
    <span class="pill">Verifier Loop</span>
    <span class="pill">Full Stack</span>
</div>
""", unsafe_allow_html=True)

st.write("")

goal = st.text_area(
    "🎯 Enter business goal",
    value="Launch an AI automation platform for small businesses",
    height=120
)

run = st.button("🚀 Run Elite Agent Workflow", use_container_width=True)

if run:
    if not goal.strip():
        st.warning("Enter a goal.")
    else:
        with st.spinner("Running planner, specialist agents, tools, memory, verifier, and report engine..."):
            try:
                response = requests.post(
                    f"{API_URL}/run-goal",
                    json={
                        "goal": goal,
                        "company_name": "AutoCorp AI",
                        "industry": "AI SaaS",
                        "target_audience": "B2B customers"
                    },
                    timeout=180
                )

                if response.status_code != 200:
                    st.error(response.text)
                    st.stop()

                st.session_state["result"] = response.json()
                st.success("Elite workflow completed.")

            except Exception as e:
                st.error(f"Error: {e}")

if "result" in st.session_state:
    result = st.session_state["result"]
    metrics = result["metrics"]

    st.markdown("## 🧭 Executive Dashboard")

    c1, c2, c3, c4, c5, c6 = st.columns(6)

    cards = [
        ("Leads", metrics["total_leads"]),
        ("Conversions", metrics["total_conversions"]),
        ("Revenue", f"${metrics['total_revenue']}"),
        ("Conv. Rate", f"{metrics['conversion_rate']}%"),
        ("LTV/CAC", metrics["ltv_cac_ratio"]),
        ("AI Score", metrics["feasibility_score"])
    ]

    for col, card in zip([c1, c2, c3, c4, c5, c6], cards):
        with col:
            st.markdown(f"""
            <div class="glass-card">
                <div class="small-label">{card[0]}</div>
                <div class="big-number">{card[1]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    if result.get("llm_enabled"):
        st.success("This run used real Ollama LLM agents.")
    else:
        st.warning("This run used fallback mode because Ollama was not available.")

    tabs = st.tabs([
        "🧠 Plan",
        "🤖 Autonomous Agents",
        "🕒 Timeline",
        "📊 Analytics",
        "⚠️ Risk",
        "✅ Verification",
        "✍️ Content",
        "📄 Report"
    ])

    with tabs[0]:
        st.markdown("### AI Generated Plan")
        st.dataframe(pd.DataFrame(result["plan"]), use_container_width=True)

        st.markdown("### Agent Task Board")
        st.dataframe(pd.DataFrame(result["agent_tasks"]), use_container_width=True)

    with tabs[1]:
        st.markdown("### Specialist Autonomous Agent Outputs")

        for item in result.get("autonomous_outputs", []):
            with st.expander(f"{item['agent']} — {item['role']}", expanded=False):
                st.markdown("#### Thought")
                st.json(item["thought"])

                st.markdown("#### Tool Outputs")
                st.json(item["tool_outputs"])

                st.markdown("#### Final Output")
                st.write(item["output"])

    with tabs[2]:
        st.markdown("### Execution Timeline")
        timeline_df = pd.DataFrame(result.get("timeline", []))
        st.dataframe(timeline_df, use_container_width=True)

        if not timeline_df.empty:
            fig = px.timeline(
                timeline_df,
                x_start="timestamp",
                x_end="timestamp",
                y="agent",
                color="status",
                title="Agent Execution Trace"
            )
            st.plotly_chart(fig, use_container_width=True)

    with tabs[3]:
        data_df = pd.DataFrame(result["business_data"])

        left, right = st.columns(2)

        with left:
            fig = px.line(data_df, x="month", y="estimated_revenue", markers=True, title="Revenue Forecast")
            st.plotly_chart(fig, use_container_width=True)

        with right:
            fig2 = px.bar(data_df, x="month", y=["leads", "conversions"], barmode="group", title="Leads vs Conversions")
            st.plotly_chart(fig2, use_container_width=True)

        left2, right2 = st.columns(2)

        with left2:
            fig3 = px.line(data_df, x="month", y="churn_rate", markers=True, title="Churn Rate")
            st.plotly_chart(fig3, use_container_width=True)

        with right2:
            fig4 = px.scatter(data_df, x="cac", y="ltv", size="estimated_revenue", hover_name="month", title="LTV vs CAC")
            st.plotly_chart(fig4, use_container_width=True)

        st.dataframe(data_df, use_container_width=True)

    with tabs[4]:
        risk_df = pd.DataFrame(result["risk_matrix"])
        st.dataframe(risk_df, use_container_width=True)

        fig5 = px.scatter(
            risk_df,
            x="probability",
            y="impact",
            size="impact",
            hover_name="risk",
            text="risk",
            title="Risk Probability vs Impact"
        )
        fig5.update_traces(textposition="top center")
        st.plotly_chart(fig5, use_container_width=True)

    with tabs[5]:
        st.markdown("### Verifier Agent Review")
        st.text_area("Verification Output", result["verification"]["review"], height=350)

        retry_status = result["verification"].get("retry_needed")
        if retry_status:
            st.warning("Verifier requested retry.")
        else:
            st.success("Verifier approved the output.")

    with tabs[6]:
        st.markdown("### Generated Content")
        st.text_area("Content", result["content"], height=450)

        st.markdown("### Execution Roadmap")
        st.text_area("Roadmap", result["roadmap"], height=450)

    with tabs[7]:
        st.markdown("### Report")
        report_path = result["report_path"]
        st.code(report_path)

        if os.path.exists(report_path):
            with open(report_path, "r", encoding="utf-8") as file:
                html = file.read()

            st.download_button(
                "⬇️ Download HTML Report",
                data=html,
                file_name="autocorp_ai_report.html",
                mime="text/html",
                use_container_width=True
            )

            with st.expander("Preview Report"):
                st.components.v1.html(html, height=800, scrolling=True)
        else:
            st.warning("Report not found locally.")

st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()
st.markdown("## 📜 Previous Runs")

try:
    r = requests.get(f"{API_URL}/runs", timeout=5)
    if r.status_code == 200:
        runs = r.json()
        if runs:
            st.dataframe(pd.DataFrame(runs), use_container_width=True)
        else:
            st.info("No previous runs yet.")
except Exception:
    st.info("Backend not available.")
