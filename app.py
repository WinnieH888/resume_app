

import streamlit as st
import pandas as pd
import plotly.express as px

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Xinlin Huang | Interactive Resume",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Resume Data
# -----------------------------
profile = {
    "name": "Xinlin (Winnie) Huang",
    "title": "Aspiring Business Analyst / Analytics Graduate Student",
    "location": "Toronto, ON",
    "phone": "(647) 762-7826",
    "email": "xinlin.huang@rotman.utoronto.ca",
    "linkedin": "https://www.linkedin.com/in/xinlin-huang8",
    "summary": (
        "Aspiring Business Analyst passionate about bridging the gap between data and business needs. "
        "Experienced in marketing analytics, customer segmentation, predictive modeling, and operations optimization. "
        "Interested in using data to support decision-making, improve processes, and generate actionable business insights."
    )
}

skills_df = pd.DataFrame([
    {"Skill": "Python", "Category": "Programming", "Proficiency": 9},
    {"Skill": "SQL", "Category": "Programming", "Proficiency": 8},
    {"Skill": "R", "Category": "Programming", "Proficiency": 8},
    {"Skill": "Stata", "Category": "Programming", "Proficiency": 6},
    {"Skill": "Excel", "Category": "Tools", "Proficiency": 9},
    {"Skill": "Power BI", "Category": "Tools", "Proficiency": 8},
    {"Skill": "Tableau", "Category": "Tools", "Proficiency": 7},
    {"Skill": "Salesforce", "Category": "Tools", "Proficiency": 6},
    {"Skill": "Apify", "Category": "Tools", "Proficiency": 6},
    {"Skill": "Google Cloud Platform", "Category": "Tools", "Proficiency": 5},
    {"Skill": "Data Modeling & Analysis", "Category": "Analytics", "Proficiency": 9},
    {"Skill": "Machine Learning", "Category": "Analytics", "Proficiency": 8},
    {"Skill": "A/B Testing", "Category": "Analytics", "Proficiency": 7},
    {"Skill": "Customer Segmentation", "Category": "Analytics", "Proficiency": 9},
])

education_df = pd.DataFrame([
    {
        "School": "Rotman School of Management, University of Toronto",
        "Program": "Master of Management Analytics",
        "Year": "2026",
        "Highlight": "Inspiring Women Scholars Award ($10,000), Entrance Award ($2,000)"
    },
    {
        "School": "University of Toronto",
        "Program": "Bachelor of Arts and Science, Double Major in Economics and Statistics",
        "Year": "2025",
        "Highlight": "GPA 3.97/4.0, Dean's List Scholar 2021–25, Jackman Scholar Award 2025"
    }
])

experience_data = [
    {
        "Company": "Staples Canada",
        "Role": "Data Scientist Intern",
        "Location": "Toronto, Ontario",
        "Dates": "Jan 2026 – Present",
        "Area": "Supply Chain Analytics",
        "Impact": "~5% lower average pick time",
        "Bullets": [
            "Built a slotting optimization pipeline using 15 months of warehouse pick-activity data and engineered a SKU popularity score.",
            "Partnered with operations stakeholders to define objective, success metrics, and rollout constraints.",
            "Formulated a Mixed-Integer Linear Programming (MILP) model using Python + Gurobi.",
            "Generated 15 relocation recommendations, achieving a 13% reduction in modeled total picking effort.",
            "Building a Looker dashboard to track weekly picking performance, congestion metrics, and hotspot utilization."
        ]
    },
    {
        "Company": "University of Toronto Mississauga",
        "Role": "Research Analyst",
        "Location": "Mississauga, Ontario",
        "Dates": "May 2025 – Jun 2025",
        "Area": "Research / Marketing Analytics",
        "Impact": "Award-winning research with global recognition",
        "Bullets": [
            "Won the Jackman Scholars Award and addressed research gaps recognized by luxury retailers globally.",
            "Collected 10,000+ Instagram posts from 13 luxury brands using Apify.",
            "Built a 7-category post classification system based on content and function.",
            "Used a Generalized Additive Model (GAM) in R to measure the impact of emojis on engagement rate.",
            "Developed strategic recommendations on emoji usage by post type."
        ]
    },
    {
        "Company": "CTR Market Research Co. Ltd",
        "Role": "Data Analyst Intern",
        "Location": "Guangzhou, China",
        "Dates": "Jun 2023 – Jun 2023",
        "Area": "Marketing / Customer Analytics",
        "Impact": "20% improvement in customer ratings within a year",
        "Bullets": [
            "Analyzed customer satisfaction for a restaurant chain using 605 survey samples.",
            "Built standardized metrics to compare branch performance and used linear regression to identify drivers.",
            "Created an Importance-Performance Matrix and identified 7 key improvement areas.",
            "Performed sentiment and keyword analysis on 5 months of online reviews using Python and R.",
            "Developed customer segmentation models to optimize marketing campaigns."
        ]
    }
]

projects_df = pd.DataFrame([
    {
        "Project": "Home Rental Recommendation System",
        "Year": "2025",
        "Tools": "Python, HTML, LLM",
        "Description": "Built a home rental recommendation system with top 20 property suggestions and LLM-generated travel plans."
    },
    {
        "Project": "Promotion Response Prediction",
        "Year": "2025",
        "Tools": "Random Forest, Feature Engineering",
        "Description": "Predicted customer purchase behavior from 34M transactions for targeted marketing."
    }
])

certifications = [
    "SQL for Data Science (2025)",
    "Data Analysis and Visualization with Power BI (2025)",
    "Marketing Analytics (2025)",
    "Sales and CRM Overview (2025)",
    "Bloomberg Market Concepts Certificate (2023)"
]

# -----------------------------
# Sidebar Widgets
# -----------------------------
st.sidebar.header("Interactive Controls")

section_focus = st.sidebar.selectbox(
    "Choose a section to focus on",
    ["Overview", "Skills", "Experience", "Education", "Projects"]
)

min_proficiency = st.sidebar.slider(
    "Minimum skill proficiency to display",
    min_value=1, max_value=10, value=7
)

selected_categories = st.sidebar.multiselect(
    "Filter skill categories",
    options=sorted(skills_df["Category"].unique()),
    default=sorted(skills_df["Category"].unique())
)

show_certifications = st.sidebar.checkbox("Show certifications", value=True)

selected_area = st.sidebar.selectbox(
    "Filter experience by area",
    ["All"] + sorted(list({item["Area"] for item in experience_data}))
)

# -----------------------------
# Header
# -----------------------------
st.title(f"{profile['name']}")
st.subheader(profile["title"])
st.write(f"📍 {profile['location']} | 📞 {profile['phone']} | 📧 {profile['email']}")
st.markdown(f"[LinkedIn]({profile['linkedin']})")

st.write("### Professional Summary")
st.write(profile["summary"])

if show_certifications:
    st.write("### Certifications")
    for cert in certifications:
        st.write(f"- {cert}")

st.divider()

# -----------------------------
# Skills
# -----------------------------
filtered_skills = skills_df[
    (skills_df["Proficiency"] >= min_proficiency) &
    (skills_df["Category"].isin(selected_categories))
]

if section_focus in ["Overview", "Skills"]:
    st.subheader("Technical Skills")
    st.dataframe(filtered_skills, use_container_width=True)

    fig = px.bar(
        filtered_skills.sort_values("Proficiency", ascending=False),
        x="Skill",
        y="Proficiency",
        color="Category",
        title="Skill Proficiency"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------
# Education
# -----------------------------
if section_focus in ["Overview", "Education"]:
    st.subheader("Education")
    st.dataframe(education_df, use_container_width=True)

st.divider()

# -----------------------------
# Experience
# -----------------------------
if selected_area == "All":
    filtered_experience = experience_data
else:
    filtered_experience = [item for item in experience_data if item["Area"] == selected_area]

if section_focus in ["Overview", "Experience"]:
    st.subheader("Professional Experience")

    exp_table = pd.DataFrame([
        {
            "Company": item["Company"],
            "Role": item["Role"],
            "Dates": item["Dates"],
            "Area": item["Area"],
            "Impact": item["Impact"]
        }
        for item in filtered_experience
    ])
    st.dataframe(exp_table, use_container_width=True)

    for item in filtered_experience:
        with st.expander(f"{item['Company']} — {item['Role']} ({item['Dates']})"):
            st.write(f"**Location:** {item['Location']}")
            st.write(f"**Area:** {item['Area']}")
            st.write(f"**Key Impact:** {item['Impact']}")
            for bullet in item["Bullets"]:
                st.write(f"- {bullet}")

st.divider()

# -----------------------------
# Projects
# -----------------------------
if section_focus in ["Overview", "Projects"]:
    st.subheader("Technical Projects")
    st.dataframe(projects_df, use_container_width=True)

st.success("Use the sidebar to interact with the resume and explore different sections.")