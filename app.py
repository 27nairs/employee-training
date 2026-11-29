import streamlit as st

# App Configuration
st.set_page_config(
    page_title="Employee Training Portal", page_icon="📚", layout="wide"
)

# Initialize session state for tracking progress if it doesn't exist
if "completed_modules" not in st.session_state:
    st.session_state.completed_modules = []

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to", ["Dashboard", "Training Modules", "Knowledge Check (Quiz)"]
)

# --- PAGE 1: DASHBOARD ---
if page == "Dashboard":
    st.title("👋 Welcome to the Employee Training Portal")
    st.write(
        "Use this portal to complete your onboarding and continuous education modules."
    )

    # Progress calculation
    total_modules = 3
    completed_count = len(st.session_state.completed_modules)
    progress_percentage = completed_count / total_modules

    st.subheader("Your Progress")
    st.progress(progress_percentage)
    st.write(
        f"You have completed **{completed_count}** out of **{total_modules}** modules."
    )

    st.info(
        "💡 Tip: Navigate to **Training Modules** to start learning or reviewing"
        " materials."
    )

# --- PAGE 2: TRAINING MODULES ---
elif page == "Training Modules":
    st.title("📖 Training Modules")

    tab1, tab2, tab3 = st.tabs(
        ["1. Company Culture", "2. Data Security Basics", "3. Workplace Safety"]
    )

    with tab1:
        st.header("Module 1: Company Culture & Values")
        st.write(
            "Welcome to the team! This module covers our core mission,"
            " values, and expected workplace conduct."
        )

        # Example embedding a video helper if relevant
        st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")  # Placeholder URL

        if st.button("Mark 'Company Culture' as Complete"):
            if "Company Culture" not in st.session_state.completed_modules:
                st.session_state.completed_modules.append("Company Culture")
                st.success("Module marked as complete!")

    with tab2:
        st.header("Module 2: Data Security Basics")
        st.markdown("""
        * **Passwords:** Use strong, unique passwords and enable Multi-Factor Authentication (MFA).
        * **Phishing:** Never click suspicious links or download attachments from unknown senders.
        * **Compliance:** Follow company privacy protocols when handling customer data.
        """)

        if st.button("Mark 'Data Security Basics' as Complete"):
            if "Data Security Basics" not in st.session_state.completed_modules:
                st.session_state.completed_modules.append("Data Security Basics")
                st.success("Module marked as complete!")

    with tab3:
        st.header("Module 3: Workplace Safety")
        st.write(
            "Learn emergency exit routes, ergonomics, and how to report hazards"
            " in the office or remote setup."
        )

        if st.button("Mark 'Workplace Safety' as Complete"):
            if "Workplace Safety" not in st.session_state.completed_modules:
                st.session_state.completed_modules.append("Workplace Safety")
                st.success("Module marked as complete!")

# --- PAGE 3: QUIZ ---
elif page == "Knowledge Check (Quiz)":
    st.title("📝 Knowledge Check")
    st.write("Test what you've learned from the modules.")

    with st.form("quiz_form"):
        st.write(
            "**Question 1: What is a best practice for keeping data secure?**"
        )
        q1_answer = st.radio(
            "Choose one:",
            (
                "Sharing your password with your manager",
                "Using unique passwords and enabling MFA",
                "Clicking links in random emails",
            ),
        )

        st.write("**Question 2: Where can you find company values?**")
        q2_answer = st.radio(
            "Choose one:",
            (
                "In Module 1: Company Culture",
                "Nowhere",
                "Hidden in the source code",
            ),
        )

        submitted = st.form_submit_button("Submit Quiz")

        if submitted:
            score = 0
            if q1_answer == "Using unique passwords and enabling MFA":
                score += 1
            if q2_answer == "In Module 1: Company Culture":
                score += 1

            st.write(f"### Your Score: {score} / 2")
            if score == 2:
                st.success("🎉 Great job! You passed the knowledge check.")
            else:
                st.warning(
                    "⚠️ Review the modules and try again to improve your score."
                )