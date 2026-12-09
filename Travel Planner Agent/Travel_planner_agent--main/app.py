import os
import html
import streamlit as st

from dotenv import load_dotenv
from groq import Groq


# Page setup
st.set_page_config(
    page_title="TRAVELLE AI | Travel Planner",
    page_icon="✈️",
    layout="wide"
)


# Custom styling
st.markdown("""
<style>

.stApp {
    background: #ffffff !important;
    background-attachment: fixed;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #243b5a;
}

/* Hero section */
.hero {
    background: linear-gradient(
        135deg,
        #dbeafe,
        #bfdbfe
    ) !important;
    padding: 55px 30px;
    border-radius: 28px;
    text-align: center;
    margin-bottom: 35px;
    border: 1px solid #bfdbfe;
    box-shadow: 0 12px 35px rgba(160, 90, 140, 0.12);
}

.hero h1 {
    color: #1e3a8a !important;
    font-size: 46px !important;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #35577f !important;
    font-size: 17px;
    font-weight: 500;
    margin: 8px 0;
}

/* Section headings */
.section-title {
    color: #1e40af !important;
    font-size: 25px;
    font-weight: 750;
    margin: 30px 0 18px 0;
}

/* Information cards */
.info-card {
    background: rgba(255, 255, 255, 0.88) !important;
    color: #243b5a !important;
    padding: 25px;
    border-radius: 22px;
    border: 1px solid #cbdff7;
    box-shadow: 0 7px 24px rgba(155, 95, 135, 0.09);
    margin-bottom: 20px;
}

.info-card p,
.info-card span {
    color: #243b5a !important;
}

.info-card b,
.info-card strong {
    color: #2563eb !important;
}

.info-card h3 {
    color: #1e40af !important;
    font-size: 25px;
    margin-top: 10px;
}

/* Form inputs */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #f8fbff !important;
    color: #243b5a !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 13px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border: 1px solid #3b82f6 !important;
    box-shadow: 0 0 0 2px #dbeafe !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #f8fbff !important;
    border-radius: 13px !important;
    border-color: #bfdbfe !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #243b5a !important;
}

[data-testid="stWidgetLabel"] p {
    color: #31527a !important;
    font-weight: 650 !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #7895b8 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        100deg,
        #3b82f6,
        #2563eb
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 15px !important;
    padding: 13px 25px !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    min-height: 48px;
    box-shadow: 0 5px 15px rgba(191, 105, 157, 0.22);
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(
        100deg,
         #2563eb,
        #1d4ed8
    ) !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(191, 105, 157, 0.28);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #eaf3ff;
    padding: 7px;
    border-radius: 15px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #35577f !important;
    border-radius: 11px;
    font-weight: 650;
}

.stTabs [aria-selected="true"] {
    background: white !important;
    color: #1d4ed8 !important;
}

/* Success message */
.success-message {
    background: linear-gradient(
        110deg,
        #dbeafe,
        #bfdbfe
    );
    color: #24466f !important;
    border: 1px solid #eac7dc;
    border-left: 5px solid #cbdff7;
    border-radius: 15px;
    padding: 17px 22px;
    margin: 18px 0;
    font-weight: 650;
    box-shadow: 0 5px 16px rgba(150, 90, 130, 0.08);
}

/* Form container */
[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.72) !important;
    border: 1px solid #cbdff7 !important;
    border-radius: 23px !important;
    padding: 28px !important;
    box-shadow: 0 8px 25px rgba(155, 95, 135, 0.08);
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 14px;
}

/* Generated AI content */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #243b5a;
    line-height: 1.75;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 {
    color: #1e40af !important;
}

[data-testid="stMarkdownContainer"] table {
    width: 100%;
    border-collapse: collapse;
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stMarkdownContainer"] th {
    background: #dbeafe !important;
    color: #1e40af !important;
    padding: 12px;
}

[data-testid="stMarkdownContainer"] td {
    background: #f8fbff !important;
    color: #243b5a !important;
    padding: 12px;
    border-bottom: 1px solid #f0dce8;
}

/* Footer */
.footer {
    text-align: center;
    color: #6683a8 !important;
    padding: 35px 15px;
    font-size: 14px;
}

hr {
    border-color: #bfdbfe !important;
}

/* Mobile layout */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 35px 15px;
    }

    .hero h1 {
        font-size: 34px !important;
    }

    .section-title {
        font-size: 21px;
    }

    [data-testid="stForm"] {
        padding: 16px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# Load Groq credentials
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

MODEL = os.getenv(
    "MODEL",
    "openai/gpt-oss-120b"
)

if not API_KEY:
    st.error(
        "GROQ_API_KEY is missing. "
        "Please add your Groq API key to the .env file."
    )
    st.stop()

client = Groq(
    api_key=API_KEY,
    max_retries=0
)


def generate_groq_content(prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=1,
            max_tokens=4000
        )

        result = response.choices[0].message.content

        if not result or not result.strip():
            raise ValueError("Groq returned an empty response.")

        return result.strip()

    except Exception as e:
        print(f"Groq API Error: {e}", flush=True)
        raise


# AI agent structure
class Agent:

    def __init__(self, name, role):
        self.name = name
        self.role = role

    def run(self, task, context=""):

        prompt = f"""
You are the {self.name} Agent.

YOUR ROLE:
{self.role}

ADDITIONAL CONTEXT:
{context}

YOUR TASK:
{task}

INSTRUCTIONS:
- Provide accurate and useful information.
- Use clear headings and subheadings.
- Use bullet points where appropriate.
- Use tables when they improve readability.
- Avoid unnecessary repetition.
- Keep the response relevant to the user's requirements.
"""

        print(f"Starting agent: {self.name}", flush=True)

        result = generate_groq_content(prompt)

        print(f"Finished agent: {self.name}", flush=True)

        return result


# Budget agent
budget = Agent(
    name="Budget",
    role="""
You are an expert travel budget planner.

Your responsibility is to prepare realistic and detailed
travel budgets in Pakistani Rupees (PKR).

Include the following categories:

1. Accommodation expenses.
2. Food and dining expenses.
3. Local transportation.
4. Tourist attractions and activities.
5. Shopping and personal expenses.
6. Emergency and miscellaneous expenses.

Additional requirements:

- Provide an itemized breakdown.
- Show the estimated cost of each category.
- Calculate the final estimated total.
- Keep the total within the user's available budget.
- Mention if the budget is too limited for the requested trip.
- Suggest practical ways to save money.
- Clearly state that all prices are estimates.
- Do not claim that prices are verified live prices.

Use a well-organized table wherever appropriate.
"""
)


# Itinerary writer agent
writer = Agent(
    name="Writer",
    role="""
You are a professional travel itinerary planner.

Your responsibility is to create detailed and practical
day-by-day travel itineraries.

Include:

1. Recommended tourist attractions.
2. Daily sightseeing activities.
3. Restaurants and food recommendations.
4. Suitable accommodation suggestions.
5. Transportation arrangements.
6. Estimated daily expenses where useful.
7. Travel tips and useful recommendations.

Additional requirements:

- Organize the itinerary by day.
- Make the schedule realistic.
- Avoid repeating attractions and activities.
- Consider the user's selected travel style.
- Consider the available travel budget.
- Include suitable activities for families when requested.
- Balance sightseeing, meals and relaxation.
- Do not claim that opening hours, prices or availability
  are currently verified.
- Do not invent live weather information.

Use clear headings and organized bullet points.
"""
)


# Run Budget first, then Writer
def orchestrate(goal):

    results = {}

    general_context = """
Currency: Pakistani Rupees (PKR).

Important instructions:

- All prices must be estimates.
- Do not claim that prices are confirmed live prices.
- Do not invent current weather information.
- Do not invent current exchange rates.
- Respect the user's available budget.
"""

    budget_task = f"""
Prepare a complete and realistic travel budget.

Use the following travel requirements:

{goal}

Provide:
- Itemized expense categories.
- Estimated costs in PKR.
- Category subtotals.
- Final estimated trip cost.
- Remaining budget, if applicable.
- Money-saving suggestions.

Keep the estimated total within the available budget.
If this is not realistically possible, explain why.
"""

    results["budget"] = budget.run(
        task=budget_task,
        context=general_context
    )

    writer_context = f"""
{general_context}

The Budget Agent has prepared the following budget:

{results["budget"]}

IMPORTANT:
Use the budget above when preparing the itinerary.
Keep the suggested activities, accommodation and
transportation suitable for the available budget.
"""

    writer_task = f"""
Create a complete day-by-day travel itinerary.

TRAVEL REQUIREMENTS:

{goal}

Use the Budget Agent's estimated expenses as a reference.

For each day, include:

- Morning activities.
- Afternoon activities.
- Evening activities.
- Food and restaurant suggestions.
- Transportation recommendations.
- Useful travel tips.

Make the schedule practical, enjoyable and realistic.
Avoid repeating attractions.
"""

    results["writer"] = writer.run(
        task=writer_task,
        context=writer_context
    )

    return results


# Session state
if "budget_result" not in st.session_state:
    st.session_state.budget_result = None

if "travel_result" not in st.session_state:
    st.session_state.travel_result = None

if "trip_details" not in st.session_state:
    st.session_state.trip_details = None


# Hero
st.html("""
<div class="hero">
    <h1>✈️ TRAVELLE AI</h1>
    <p>Your Helpful AI Travel Partner</p>
    <p>Plan beautiful trips, manage your budget and explore destinations with AI.</p>
</div>
""")


# Introduction
st.markdown(
    '<div class="section-title">🌸 Where are we going today?</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="info-card">
    <h3>🌷 Let's plan your next adventure!</h3>
    <p>Choose your destination, set your budget, and let your AI agents prepare your travel plan.</p>
</div>
""")


# Travel form
with st.form("travel_form"):

    st.markdown(
        '<div class="section-title">🧳 Customize Your Trip</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        city = st.text_input(
            "Destination City",
            placeholder="e.g. Karachi, Lahore, Islamabad, Dubai"
        )

        travel_budget = st.number_input(
            "Total Budget (PKR)",
            min_value=1000,
            max_value=10000000,
            value=50000,
            step=1000
        )

    with col2:

        days = st.number_input(
            "Trip Duration (Days)",
            min_value=1,
            max_value=30,
            value=3,
            step=1
        )

        travel_style = st.selectbox(
            "Travel Style",
            [
                "Budget Friendly",
                "Balanced",
                "Luxury",
                "Adventure",
                "Family Trip",
                "Cultural Exploration"
            ]
        )

    additional_requirements = st.text_area(
        "Additional Travel Requirements",
        placeholder=(
            "Example: Include famous restaurants, "
            "historical places, shopping areas, "
            "and family-friendly activities."
        ),
        height=110
    )

    generate = st.form_submit_button(
        "✨ Generate My Travel Plan",
        use_container_width=True
    )


# Generate travel plan
if generate:

    if not city.strip():

        st.warning("Please enter a destination city.")

    else:

        goal = f"""
Prepare a complete travel plan using the following details.

DESTINATION:
{city.strip()}

TOTAL AVAILABLE BUDGET:
PKR {travel_budget:,.0f}

TRIP DURATION:
{int(days)} days

TRAVEL STYLE:
{travel_style}

ADDITIONAL REQUIREMENTS:
{additional_requirements.strip() or "No additional requirements."}

GENERAL REQUIREMENTS:

1. Prepare a realistic itemized budget in PKR.
2. Keep the estimated budget within the available limit.
3. Create a detailed day-by-day itinerary.
4. Include famous and worthwhile tourist attractions.
5. Suggest restaurants and local food options.
6. Include suitable accommodation suggestions.
7. Include estimated transportation expenses.
8. Include useful travel tips.
9. Avoid repeating activities.
10. Make the plan suitable for the selected travel style.

IMPORTANT:
All costs must be clearly identified as estimates.
Do not present unverified prices as current confirmed prices.
Do not invent live weather information.
"""

        try:

            with st.spinner(
                "✨ Your AI travel agents are planning..."
            ):

                results = orchestrate(goal)

            st.session_state.budget_result = results.get(
                "budget",
                "Budget information is unavailable."
            )

            st.session_state.travel_result = results.get(
                "writer",
                "Travel itinerary is unavailable."
            )

            st.session_state.trip_details = {
                "city": city.strip(),
                "budget": travel_budget,
                "days": int(days),
                "style": travel_style
            }

            st.html(f"""
            <div class="success-message">
                Your travel plan for {html.escape(city.strip())} is ready!
            </div>
            """)

        except Exception as e:

            error_message = str(e)

            status_code = getattr(e, "status_code", None)

            if status_code == 429 or "429" in error_message:

                st.error(
                    "Groq API rate limit reached. "
                    "Please wait before generating another plan. "
                    "You can also check your Groq account limits."
                )

            elif status_code in [401, 403] or any(
                code in error_message
                for code in ["401", "403"]
            ):

                st.error(
                    "Groq API authentication failed. "
                    "Please verify your GROQ_API_KEY in the .env file."
                )

            elif status_code in [500, 502, 503, 504] or any(
                code in error_message
                for code in ["500", "502", "503", "504"]
            ):

                st.error(
                    "Groq is temporarily unavailable. "
                    "Please try again later."
                )

            else:

                st.error(f"Something went wrong: {error_message}")

            print(
                f"Application Error: {error_message}",
                flush=True
            )


# Travel dashboard
if (
    st.session_state.budget_result
    or st.session_state.travel_result
):

    st.markdown("---")

    st.markdown(
        '<div class="section-title">💗 Your Travel Dashboard</div>',
        unsafe_allow_html=True
    )

    details = st.session_state.trip_details

    if details:

        col1, col2, col3 = st.columns(3)

        safe_city = html.escape(str(details["city"]))

        with col1:
            st.html(f"""
            <div class="info-card">
                <b>📍 Destination</b>
                <h3>{safe_city}</h3>
            </div>
            """)

        with col2:
            st.html(f"""
            <div class="info-card">
                <b>💰 Total Budget</b>
                <h3>PKR {details['budget']:,.0f}</h3>
            </div>
            """)

        with col3:
            st.html(f"""
            <div class="info-card">
                <b>🗓️ Duration</b>
                <h3>{details['days']} Days</h3>
            </div>
            """)

        st.caption(f"Travel style: {details['style']}")

    budget_tab, plan_tab = st.tabs([
        "💰 Travel Budget",
        "🗺️ Travel Itinerary"
    ])

    with budget_tab:

        st.html("""
        <div class="info-card">
            <h3>💰 Your AI-generated travel budget</h3>
            <p>Explore your estimated expenses and savings.</p>
        </div>
        """)

        if st.session_state.budget_result:

            st.markdown(st.session_state.budget_result)

        else:

            st.info("Budget information is not available.")

    with plan_tab:

        st.html("""
        <div class="info-card">
            <h3>🗺️ Your AI-generated travel itinerary</h3>
            <p>Explore your day-by-day travel adventure.</p>
        </div>
        """)

        if st.session_state.travel_result:

            st.markdown(st.session_state.travel_result)

        else:

            st.info("Travel itinerary is not available.")


# Footer
st.html("""
<div class="footer">
    💗 Made with love by Travelle AI ✈️
    <br><br>
    Powered by Groq AI and Multi-Agent Architecture
</div>
""")
