import streamlit as st
import spacy
from spacy import displacy
import fitz  # PyMuPDF
import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# Load spaCy model
nlp = spacy.load("en_core_web_sm")
# nlp = spacy.load("en_core_web_trf")
# Page Config
st.set_page_config(page_title="NERPro", layout="wide")
st.title("🧠 NERPro: Named Entity Recognition Platform")

# DEMO Text
demo_text = (
    "On Monday, July 4, 2022, Barack Obama, a Democrat from the United States, "
    "delivered a speech at Stanford University in California at 9:00 AM, announcing a "
    "$5 million investment in Apple Inc. to develop a smartphone that speaks Mandarin, "
    "weighing only 200 grams; the second prototype was unveiled during the TechSummit 2022, "
    "protected under Patent Law 108, held near the Pacific Ocean."
)

# --- SESSION STATE FOR TEXT AREA
if "user_text" not in st.session_state:
    st.session_state["user_text"] = ""

# --- FILE UPLOAD
uploaded_file = st.file_uploader("📄 Upload a PDF File", type=["pdf"])
if uploaded_file is not None:
    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        pdf_text = ""
        for page in doc:
            pdf_text += page.get_text()
    st.session_state["user_text"] = pdf_text
    st.success("PDF text extracted successfully!")

# --- DEMO BUTTON
if st.button("🧪 Use Demo Text (All Entity Types)"):
    st.session_state["user_text"] = demo_text

# --- TEXT INPUT
user_input = st.text_area("📝 Enter or review the text:", value=st.session_state["user_text"], height=200)

# --- NER ANALYSIS
if st.button("🔍 Analyze Entities"):
    if user_input.strip() == "":
        st.warning("Please provide some input text.")
    else:
        doc = nlp(user_input)

        # ENTITY VISUALIZATION
        st.subheader("🧠 Named Entities Visualization")
        html = displacy.render(doc, style="ent", jupyter=False)
        st.markdown(html, unsafe_allow_html=True)

        # ENTITY TABLE
        st.subheader("📋 Entity Details Table")
        if doc.ents:
            data = [{"Text": ent.text, "Label": ent.label_, "Explanation": spacy.explain(ent.label_)} for ent in doc.ents]
            df = pd.DataFrame(data)
            st.dataframe(df)

            # CSV DOWNLOAD
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Download Entities as CSV", data=csv, file_name="ner_results.csv", mime="text/csv")

            # BAR CHART
            st.subheader("📊 Entity Count Chart")
            entity_counts = df["Label"].value_counts()
            fig, ax = plt.subplots()
            entity_counts.plot(kind="bar", color="skyblue", ax=ax)
            ax.set_xlabel("Entity Type")
            ax.set_ylabel("Count")
            ax.set_title("Distribution of Named Entity Types")
            st.pyplot(fig)

        else:
            st.info("No named entities found in the text.")

# --- SIDEBAR
st.sidebar.header("ℹ️ Entity Types Supported")
for label in nlp.get_pipe("ner").labels:
    st.sidebar.write(f"• {label} — {spacy.explain(label)}")
