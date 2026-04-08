import streamlit as st

from config.config import ConfigLoader
from factories.component_factory import ComponentFactory
from core.pipeline import Pipeline


# Setup pipeline
config = ConfigLoader()

pipeline = Pipeline(
    ComponentFactory.get_input_handler(config.get("input_handler")),
    ComponentFactory.get_parser(config.get("parser")),
    ComponentFactory.get_analyzer(),
    ComponentFactory.get_decision_engine(config.get("decision_engine")),
    ComponentFactory.get_response_generator()
)

st.title("Smart Document Processor")

# Input choice
input_type = st.radio("Choose Input Type", ["Text", "File"])

if input_type == "Text":
    user_input = st.text_area("Enter your text")

    if st.button("Process"):
        if user_input:
            result = pipeline.run(user_input)
            st.success(result)
        else:
            st.warning("Please enter some text")

else:
    uploaded_file = st.file_uploader("Upload a text file", type=["txt"])

    if st.button("Process File"):
        if uploaded_file is not None:
            content = uploaded_file.read().decode("utf-8")
            result = pipeline.run(content)  # using text handler
            st.success(result)
        else:
            st.warning("Please upload a file")