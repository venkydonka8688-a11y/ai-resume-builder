import streamlit as st

# Browser title
st.set_page_config(page_title="Resume Boost AI")

# Logo
st.image("logo.png", width=500)

# Main heading
st.title("🚀 Resume Boost AI")

st.subheader("Professional Resume Builder for Students")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    ["Home", "Build Resume"]
)

# HOME PAGE
if page == "Home":

    st.header("Welcome to Resume Boost AI")

    st.write(
        "This application helps beginners create professional resumes easily."
    )

    st.write("### Features")

    st.write("✅ Professional Resume Builder")
    st.write("✅ Skill Suggestions")
    st.write("✅ Resume Improvement Tips")
    st.write("✅ Beginner Friendly")
    st.write("✅ Chrome Based Application")

# BUILD RESUME PAGE
elif page == "Build Resume":

    st.header("📄 Build Your Resume")

    # Personal details
    st.subheader("👤 Personal Details")

    name = st.text_input("Full Name")

    email = st.text_input("Email")

    phone = st.text_input("Phone Number")

    location = st.text_input("Location")

    # Education
    st.subheader("🎓 Education Details")

    degree = st.text_input("Degree")

    college = st.text_input("College Name")

    cgpa = st.text_input("CGPA / Percentage")

    # Skills
    st.subheader("💻 Skills")

    skills = st.text_area(
        "Enter Skills",
        "Python, SQL, HTML, CSS"
    )

    # Projects
    st.subheader("🚀 Projects")

    projects = st.text_area(
        "Enter Projects",
        "AI Emotion Music Player"
    )

    # Objective
    st.subheader("🎯 Career Objective")

    objective = st.text_area(
        "Career Objective",
        "Motivated student eager to learn and grow in technology."
    )

    # Generate button
    if st.button("Generate Resume"):

        st.success("Resume Generated Successfully ✅")

        # Resume Suggestions
        st.subheader("💡 Resume Suggestions")

        skills_lower = skills.lower()

        if "python" not in skills_lower:
            st.warning("Add Python skill")

        if "sql" not in skills_lower:
            st.warning("Add SQL skill")

        if len(projects) < 20:
            st.warning("Add more project details")

        if len(objective) < 30:
            st.warning("Write a stronger career objective")

        st.success("Good resume structure 👍")

        # Resume Output
        st.subheader("📄 Generated Resume")

        st.markdown(f'''
# {name}

📧 {email}

📱 {phone}

📍 {location}

---

## 🎯 Career Objective

{objective}

---

## 🎓 Education

- Degree: {degree}
- College: {college}
- CGPA/Percentage: {cgpa}

---

## 💻 Skills

{skills}

---

## 🚀 Projects

{projects}

---

## 🌟 Strengths

- Quick Learner
- Team Player
- Problem Solving
- Communication Skills

---

## 📚 Declaration

I hereby declare that the information provided is true to the best of my knowledge.
''')
