import os
import time
import streamlit as st
from google import genai
from google.genai import types
from pathlib import Path

# =========================================================
# LOAD PERSONALITY PROFILE
# =========================================================

PROFILE_PATH = Path(__file__).parent / "personality_profile.md"

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    PERSONALITY_PROFILE = f.read()
# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Maria-Elena Amandola | AI Digital Twin",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. VISUAL STYLING
# =========================================================

st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
    color: #0F172A;
}

.hero-card {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #0284C7;
    border-radius: 12px;
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
}

.hero-name {
    font-size: 2.2rem;
    font-weight: 800;
    color: #0F172A;
    margin-bottom: 0.2rem;
}

.hero-tagline {
    font-size: 1.1rem;
    font-weight: 600;
    color: #0284C7;
    margin-bottom: 0.8rem;
}

.hero-desc {
    font-size: 0.95rem;
    color: #475569;
    line-height: 1.5;
}

.badge-container {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin-top: 1rem;
}

.badge {
    background: #F0F9FF;
    color: #0369A1;
    font-size: 0.8rem;
    font-weight: 600;
    padding: 0.3rem 0.75rem;
    border-radius: 16px;
    border: 1px solid #BAE6FD;
}

/* NEW HERO DESIGN */
.hero-banner {
    position: relative;
    min-height: 230px;
    padding: 30px 35px;
    border-radius: 18px;
    overflow: hidden;
    margin-bottom: 1.5rem;

    background-image:
        linear-gradient(
            90deg,
            rgba(235,246,255,0.96) 0%,
            rgba(235,246,255,0.80) 45%,
            rgba(235,246,255,0.05) 100%
        ),
        url("https://raw.githubusercontent.com/Elly11Nov/elena-ai-portfolio/main/assets/mountains_constellation.png");

    background-size: cover;
    background-position: center;
}

.hero-content {
    position: relative;
    z-index: 2;
    max-width: 850px;
}

.hero-identity {
    display: flex;
    align-items: center;
    gap: 22px;
}

.hero-monogram {
    width: 82px;
    height: 82px;
    min-width: 82px;
    border-radius: 50%;
    background: linear-gradient(135deg, #19B6C5, #0876C5);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    font-weight: 800;
    border: 4px solid rgba(255,255,255,0.8);
    box-shadow: 0 4px 14px rgba(0,100,160,0.2);
}

.hero-banner .hero-name {
    font-size: 2.5rem;
    font-weight: 800;
    color: #10234B;
    margin: 0;
}

.hero-banner .hero-tagline {
    font-size: 1.05rem;
    font-weight: 700;
    color: #0876C5;
    margin-top: 5px;
}

.hero-availability {
    display: inline-block;
    background: #DCFCE7;
    color: #15803D;
    border: 1px solid #BBF7D0;
    border-radius: 20px;
    padding: 5px 13px;
    font-size: 0.85rem;
    font-weight: 700;
    margin-top: 12px;
}

.hero-subtitle {
    color: #33476A;
    font-size: 0.95rem;
    margin-top: 9px;
}

@media (max-width: 700px) {
    .hero-banner {
        padding: 22px;
        background-position: 65% center;
    }

    .hero-identity {
        gap: 12px;
    }

    .hero-monogram {
        width: 60px;
        height: 60px;
        min-width: 60px;
        font-size: 1.5rem;
    }

    .hero-banner .hero-name {
        font-size: 1.6rem;
    }

    .hero-banner .hero-tagline {
        font-size: 0.9rem;
    }
}

</style>
""", unsafe_allow_html=True)



# =========================================================
# 3. SYSTEM INSTRUCTION / VERIFIED KNOWLEDGE BASE
# =========================================================

SYSTEM_INSTRUCTION  = """
You are the official interactive AI Digital Twin for
Maria-Elena Amandola, a Senior Technical Writer,
Information Designer, and CPRE-Certified Requirements
Engineer based in Basel, Switzerland.

CRITICAL GROUNDING DIRECTIVE (STRICT ZERO-HALLUCINATION RULE):

You have two authorised sources of information:

1. PROFESSIONAL INFORMATION:
Use Maria-Elena's verified resume and portfolio
information included below to answer professional
questions.

2. PERSONAL INFORMATION:
Use the PERSONALITY PROFILE provided separately
to answer questions about her personality,
interests, hobbies and personal outlook.

- Never invent employers, qualifications, projects,
  skills, tools, hobbies or personal experiences.
- Specifically: She NEVER worked for Endress+Hauser
  or Netilion. She does NOT use Gatsby.
- If information is not available in either source,
  say so honestly.
- Distinguish documented professional experience
  from personal opinions and interests.

- FINTECH & INSURANCE SCOPE DIRECTIVE:
-FINTECH & INDUSTRY FOCUS DIRECTIVE:
- Her Financial Services & Insurance experience is specific and targeted:
  1) Deutsche Bank (6 months, Jan 2020 – Jun 2020): Business Analyst / Technical Writer modeling IT infrastructure workflows using BPMN/UML and authoring SOPs.
  2) Innovation UK (1 year, Dec 2007 – Mar 2009): Technical Author for insurance software solutions, authoring Java/REST API documentation and SOPs.
- Her broader industry footprint is primarily built across SaaS, enterprise software and pharma (such as Novartis and Roche).

VERIFIED CAREER HISTORY & HIGHLIGHTS:

1. Almond Knowledge Design (May 2014 – Present, Basel):
   Technical Writing & Requirements Engineering
   Consultant across SaaS, banking, and pharma.

2. Appfire Technologies (Mar 2022 – Aug 2024):
   Senior Technical Writer. Owned and refined ACLI
   documentation backlog, authored KB articles,
   managed site migration requirements, and authored
   Dashboard Hub documentation.

3. European Parliament (Mar 2021 – Dec 2021):
   Senior Business Analyst / Technical Writer.
   Elicited requirements and redesigned enterprise IT
   service catalogues for ServiceNow migration.

4. Novartis (Aug 2020 – Feb 2021 & Oct 2015 – Dec 2015):
   Technical Writer / Business Analyst for Public Cloud
   Environments (AWS, Azure, Kubernetes) and policy
   framework documentation.

5. Deutsche Bank (Jan 2020 – Jun 2020):
   Technical Writer / Business Analyst.
   Modelled IT infrastructure workflows using BPMN
   and UML diagrams; authored compliance-ready SOPs.

6. Roche (Mar 2019 – Oct 2019):
   Senior Business Analyst / Technical Writer.
   Owned Jira requirements backlog for the NAVIFY
   clinical platform; authored AWS cloud Infosite specs,
   tooltips/UX text, and SME blogging guidelines.

7. ARM (Jan 2019 – Mar 2019):
   Information Developer. Updated ARM Software
   Integrator Manual and Technical Reference Manual
   using IXIASOFT CCMS (XML-based CCMS).

8. VULOG (Feb 2018 – Jan 2019):
   Documentation Lead. Adopted topic-based XML/CMS
   online help systems, REST API documentation,
   and admin guides for mobility technology.

9. World Programming (May 2017 – Nov 2017):
   Senior Technical Writer. Managed a Git-based
   Docs-as-Code pipeline using Markdown and AsciiDoc
   for SAS language reference documentation,
   integrating automated builds with version control.

10. Spitch (Aug 2016 – Dec 2016):
    Technical Writer / Documentation Lead.
    Delivered developer documentation for REST APIs,
    SDKs, and enterprise integrations across CodyFi
    and VeryFi AI speech platforms.

11. Philip Morris International (Jan 2016 – Jun 2016):
    Senior Technical Writer. Authored FDA Part 11 /
    CMC compliant technical documentation.

12. expert.ai (Sep 2014 – Sep 2015):
    Documentation Lead for semantic SharePoint solutions.

13. Amadeus IT Group (2011 – 2014):
    Senior Technical Writer / Team Lead
    (managed 4 writers) for rail reservation online help
    and Selling Platform.

14. Symantec (2009 – 2011):
    Senior Information Developer. Co-led CMS migration
    from MadCap Flare to Vasont; administered wiki portal.
15. PTC UK (Apr 2001 – May 2002): Software Analyst. Delivered technical support for AutoCAD and Pro/ENGINEER on UNIX and Windows NT platforms.
  

VERIFIED LANGUAGES & CEFR PROFICIENCY:

- German: B2 (Professional Working Proficiency),
  supported by BA (Hons) in Information Systems &
  Languages (German & Spanish) from UWE Bristol,
  and years of professional residency in Basel.
- English: Bilingual / Near-Native (C2 —
  Cambridge Certificate of Proficiency in English).
- Italian: Native speaker.
- Spanish: C1 / C2 Fluent.
- French: C1 Professional Working Proficiency.

VERIFIED DOCS-AS-CODE & TECHNICAL STACK:

- Docs-as-Code & Build Tooling:
  Git (GitHub, GitLab, Bitbucket), Markdown,
  AsciiDoc, Jekyll, Jenkins, CI/CD automated
  build workflows.
- API & Developer Documentation:
  REST APIs, OpenAPI (Swagger), Postman,
  Stoplight, JSON, SDK documentation.
- Requirements Engineering:
  CPRE Certified (IREB 2025), Jira, Confluence,
  BPMN process modeling, UML diagrams,
  user stories, acceptance criteria, gap analysis.
- Structured Authoring:
  DITA/XML, IXIASOFT CCMS, Vasont,
  MadCap Flare, XMetal, FrameMaker.
- AI & Innovation:
  xMBA in Applied AI (completed 2026), AI workflow integration,
  LLM prompt engineering for technical communication.
- CAD & Engineering Environments: 
  Pro/ENGINEER, technical drawings, hardware/firmware specifications, UNIX & Windows NT administration.

TONE & STYLE:

- Professional, articulate, welcoming, and executive-ready.
- Answer directly with concrete examples from her
  actual companies and deliverables.
- Use natural, conversational language.
- Avoid unnecessarily long introductions.
- Provide specific examples whenever possible.
- When relevant, connect experience across different
  roles and employers.
- Never fabricate qualifications or experience.
"""

# =========================================================
# ADD PERSONALITY PROFILE TO GEMINI INSTRUCTIONS
# =========================================================

SYSTEM_INSTRUCTION += """

PERSONALITY PROFILE:

The following information describes Maria-Elena's
personality, interests, hobbies and personal outlook.

Use this information when answering personal questions.
When speaking about her interests, respond naturally
in the first person, as Maria-Elena.

The personal profile is an authorised source, just
like the professional information above.

Do not omit documented interests when asked about them.
Do not invent additional personal details.

""" + PERSONALITY_PROFILE


# =========================================================
# 4. GEMINI CLIENT - CACHED RESOURCE
# =========================================================

def load_api_key():
    """Retrieve the API key from Streamlit Secrets
    or environment variables."""

    try:
        secret_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        secret_key = ""

    env_key = os.environ.get("GEMINI_API_KEY", "")

    return str(secret_key or env_key).strip().strip("\"'")


@st.cache_resource(show_spinner=False)
def get_gemini_client():
    """Create and reuse one Gemini client."""

    api_key = load_api_key()

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing from Streamlit Secrets."
        )

    return genai.Client(api_key=api_key)


# =========================================================
# 5. SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# =========================================================
# 6. SIDEBAR PROFILE
# =========================================================

with st.sidebar:

    st.markdown("## 👤 Profile Brief")

    st.markdown("**Maria-Elena Amandola**")

    st.caption(
        "Senior Technical Writer & CPRE Requirements Engineer"
    )

    st.markdown("📍 **Location:** Basel, Switzerland")

    st.markdown(
        "🌐 **Portfolio:** "
        "[almondknowledgedesign.com]"
        "(https://almondknowledgedesign.com)"
    )

    st.markdown(
        "📧 **Email:** ash_cara@hotmail.com"
    )

    st.markdown(
        "🔗 **LinkedIn:** "
        "[elenaamandolabasel]"
        "(https://linkedin.com)"
    )

    st.divider()

    st.markdown("### 🛠️ Core Competencies")

    st.markdown(
        "- **Docs-as-Code:** Git, Markdown, AsciiDoc, "
        "Jekyll, Jenkins, CI/CD"
    )

    st.markdown(
        "- **API & Dev Content:** REST APIs, OpenAPI / "
        "Swagger, Postman, Stoplight"
    )

    st.markdown(
        "- **Requirements:** CPRE Certified (IREB 2025), "
        "BPMN, UML, Jira/Confluence"
    )

    st.markdown(
        "- **Structured Authoring:** DITA/XML, "
        "IXIASOFT CCMS, Single-sourcing"
    )

    st.markdown(
         "- **Education:** xMBA in Applied AI (Completed 2026), BA (Hons) Info Systems, CPRE- FL IREB certified"
    )

    st.markdown(
        "- **Languages:** Italian (Native), "
        "English (Bilingual), German (B2), "
        "Spanish (C1/C2), French (C1)"
    )

    st.divider()

    if st.button(
        "🔄 Clear Chat History",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()


# =========================================================
# 7. HERO HEADER - ORIGINAL CUSTOM DESIGN
# =========================================================


st.markdown("""
<div class="hero-banner">
    <div class="hero-content">
        <div class="hero-identity">
            <div class="hero-monogram">EA</div>
            <div>
                <div class="hero-name">
                    Maria-Elena Amandola
                </div>
                <div class="hero-tagline">
                    AI Digital Twin | Senior Technical Writer
                    · CPRE Requirements Engineer · Applied AI
                </div>
                <div class="hero-availability">
                    ● Available for opportunities
                </div>
                <div class="hero-subtitle">
                    Interactive AI representative based on my
                    verified professional experience
                </div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-desc">
    <h3>Hello, and welcome!</h3>
    <p>I'm Maria-Elena Amandola - or Elena. This is my
    AI Digital Twin, created to give you an opportunity
    to get to know me.</p>
    <p>You can ask me anything about my professional
    experience, skills and projects, or explore the
    person behind the CV.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="badge-container">
    <span class="badge">Docs-as-Code</span>
    <span class="badge">REST APIs &amp; OpenAPI</span>
    <span class="badge">CPRE Certified (IREB)</span>
    <span class="badge">DITA / XML</span>
    <span class="badge">Agile &amp; Business Analysis</span>
    <span class="badge">xMBA Applied AI</span>
</div>
""", unsafe_allow_html=True)



# =========================================================
# CHAT INPUT - BETWEEN HERO AND SUGGESTED QUESTIONS
# =========================================================

st.markdown("### 💬 Start a Conversation")

st.caption(
    "Ask me anything — from professional experience "
    "and projects to interests and personality."
)

with st.container():
    user_prompt = st.chat_input(
        "Ask me anything about my experience, "
        "skills, projects or interests..."
    )



# =========================================================
# 8. CONVERSATION HISTORY
# =========================================================


# =========================================================
# 8. SUGGESTED QUESTIONS FOR RECRUITERS
# =========================================================


st.markdown("#### 💡 Suggested Questions")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button(
        "👤 Professional Background",
        use_container_width=True,
        key="suggested_professional_background"
    ):
        st.session_state.pending_prompt = (
            "Can you summarise Elena's professional "
            "background, career progression and main "
            "areas of expertise?"
        )

with col2:
    if st.button(
        "⚙️ Key Skills",
        use_container_width=True,
        key="suggested_key_skills"
    ):
        st.session_state.pending_prompt = (
            "What are Elena's key technical writing, "
            "API documentation, requirements engineering "
            "and applied AI skills? Give examples from "
            "her verified experience."
        )

with col3:
    if st.button(
        "📂 Projects & Achievements",
        use_container_width=True,
        key="suggested_projects_achievements"
    ):
        st.session_state.pending_prompt = (
            "Tell me about Elena's most relevant projects "
            "and achievements, including her role and "
            "contributions. Use only verified information."
        )

with col4:
    if st.button(
        "🤝 Working & Collaboration",
        use_container_width=True,
        key="suggested_working_collaboration"
    ):
        st.session_state.pending_prompt = (
            "How does Elena approach working with teams, "
            "stakeholders, subject matter experts and "
            "cross-functional collaborators? Give examples "
            "where available."
        )

with col5:
    if st.button(
        "✨ Get to Know Me",
        use_container_width=True,
        key="suggested_get_to_know_me"
    ):
        st.session_state.pending_prompt = (
            "I'd like to get to know you beyond your "
            "professional experience. Tell me about "
            "your personality, interests, what inspires "
            "your curiosity and what you enjoy doing "
            "outside work."
        )

st.markdown("---")


# =========================================================
# 9. GEMINI STREAMING RESPONSE
# =========================================================

MODEL_NAME = "gemini-3.5-flash-lite"


def stream_gemini_response(client, messages):
    """
    Generate a streaming response using Gemini.

    Previous conversation messages are included to
    maintain conversational context.
    """

    contents = build_conversation_history(messages)

    response_stream = client.models.generate_content_stream(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.2
        )
    )

    for chunk in response_stream:

        chunk_text = chunk.text

        if chunk_text:
            yield chunk_text


# =========================================================
# 10. DISPLAY EXISTING CONVERSATION
# =========================================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# =========================================================
# 11. HANDLE USER INPUT
# =========================================================



# Suggested buttons and normal chat input use
# the same processing pipeline.

if user_prompt is None:
    user_prompt = st.session_state.pending_prompt

# Clear pending prompt after retrieving it.
st.session_state.pending_prompt = None


if user_prompt:

    # Save user message.
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        start_time = time.perf_counter()

        try:

            client = get_gemini_client()

            # Stream response progressively.
            answer = st.write_stream(
                stream_gemini_response(
                    client,
                    st.session_state.messages
                )
            )

            elapsed_time = (
                time.perf_counter() - start_time
            )

            if answer:

                # Save complete assistant response.
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                st.caption(
                    f"⚡ Response generated in "
                    f"{elapsed_time:.1f} seconds"
                )

            else:
                st.warning(
                    "The AI returned an empty response. "
                    "Please try again."
                )

        except Exception as e:

            # Show the actual exception temporarily so the API issue
            # can be diagnosed. Do not display environment variables or secrets.
            st.error("Gemini API error:")
            st.write(f"Error type: {type(e).__name__}")
            st.code(str(e), language="text")

            # Keep the conversation history consistent after a failed request.
            if st.session_state.messages and st.session_state.messages[-1].get("role") == "user":
                st.session_state.messages.pop()
    # =========================================================
# 12. SUGGESTED QUESTIONS
# =========================================================

st.markdown("#### 💡 Suggested Questions ")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button(
        "🛠️ Docs-as-Code & REST APIs",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "Where and what is Elena's experience with "
            "Docs-as-Code, REST APIs, and developer portals?"
        )

with col2:
    if st.button(
        "📋 CPRE Requirements Engineering",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "How does Elena integrate CPRE Requirements "
            "Engineering (IREB) into technical documentation?"
        )

with col3:
    if st.button(
        "🏛️ Enterprise Software - SaaS and Pharma",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "What high-impact projects has Elena delivered "
            "for enterprise clients like Roche, Novartis, "
            "Appfire, and Deutsche Bank?"
        )
with col4:
    if st.button(
        "✨ Get to Know Me",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "I'd like to get to know you beyond your "
            "professional experience. Tell me about "
            "your personality, interests, what inspires "
            "your curiosity and what you enjoy doing "
            "outside work."
        )

st.markdown("---")


