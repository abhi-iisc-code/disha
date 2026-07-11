import streamlit as st
import anthropic

st.set_page_config(page_title="Disha", page_icon="🧭", layout="centered")

st.title("Disha 🧭")
st.subheader("Ek path. Roz ek kaam. Bas.")
st.caption("Roadmap paralysis ka ilaaj — ek opinionated plan, alternatives nahi.")

goal = st.text_input("🎯 Tumhara goal kya hai?", placeholder="e.g. Apple internship in 6 months")
skills = st.text_area("🛠️ Abhi kya aata hai?", placeholder="e.g. Python basics, chemistry background, web dev")
hours = st.slider("⏰ Hafte mein kitne ghante?", min_value=2, max_value=40, value=10)

if st.button("Mera plan banao", type="primary"):
    if not goal.strip():
        st.warning("Pehle goal toh batao 😄")
    else:
        try:
            with st.spinner("Disha soch rahi hai... 🧭"):
                client = anthropic.Anthropic()

                prompt = f"""You are Disha, a no-nonsense mentor for Indian students.
The student's goal: {goal}
Current skills: {skills}
Hours available per week: {hours}

Create ONE opinionated 4-week plan. Rules:
- Week-by-week breakdown, each week has a clear theme
- For each week, give exactly ONE concrete task per day (6 days, 1 rest day)
- No alternatives, no "you could also try" — ONE path only
- End with a short "Why this order" section explaining your reasoning
- Write in simple Hinglish, friendly but direct
- Keep it realistic for {hours} hours/week"""

                message = client.messages.create(
                    model="claude-sonnet-4-6",
                    max_tokens=2000,
                    messages=[{"role": "user", "content": prompt}]
                )

                plan = message.content[0].text
                st.markdown(plan)
                st.download_button("📥 Plan download karo", plan, file_name="disha_plan.md")
                st.success("Plan ready. Ab planning band, kaam shuru 😄")
        except anthropic.AuthenticationError:
            st.error("API key set nahi hai ya galat hai. Terminal mein 'set ANTHROPIC_API_KEY=...' chalake dobara app start karo.")
        except Exception as e:
            st.error(f"Kuch gadbad hui: {e}")