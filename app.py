import streamlit as st
from agent_loop import generate_valid_component

st.set_page_config(page_title="Guided Component Architect", layout="wide")

st.title("🧠 Guided Component Architect")
st.markdown("Generate Angular components that strictly follow a design system.")

user_prompt = st.text_area(
    "Describe the component you want:",
    placeholder="A glassmorphism login card centered on the screen",
    height=120
)

if st.button("Generate Component"):

    if not user_prompt.strip():
        st.warning("Please enter a description.")
    else:
        with st.spinner("Generating valid component..."):
            component_code = generate_valid_component(user_prompt)


        if component_code is not None and component_code.strip() != "":
            st.success("✅ Valid component generated!")
            st.code(component_code, language="typescript")

            st.download_button(
                label="Download .ts File",
                data=component_code,
                file_name="generated.component.ts",
                mime="text/plain"
            )
        else:
            st.error("❌ Unable to generate a valid component. Try simplifying your request.")