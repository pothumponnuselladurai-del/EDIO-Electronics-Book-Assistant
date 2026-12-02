
import streamlit as st

from pdf_processor import extract_pdf
from retrieval import HybridSearch
from calculator import ohms_law
from evaluation import evaluate_search
from test_questions import TEST_QUESTIONS


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Electronics Book Assistant",
    page_icon="⚡",
    layout="wide"
)


# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.title("⚡ Electronics Book Assistant")

st.caption(
    "AI-powered Electronics Textbook Assistant "
    "for Diploma and B.E. Students"
)

st.write(
    "Upload electronics textbooks, search relevant content, "
    "view PDF page references and solve numerical problems."
)


# --------------------------------
# PDF UPLOAD
# --------------------------------

st.header("1. Upload Electronics Textbooks")

uploaded_files = st.file_uploader(
    "Upload your James M. Fiore textbook PDFs",
    type=["pdf"],
    accept_multiple_files=True
)


if st.button("Build Textbook Index", type="primary"):

    if not uploaded_files:

        st.warning("Please upload at least one PDF.")

    else:

        all_chunks = []

        try:

            with st.spinner("Processing textbook PDFs..."):

                for uploaded_file in uploaded_files:

                    uploaded_file.seek(0)

                    chunks = extract_pdf(uploaded_file)

                    all_chunks.extend(chunks)

            if not all_chunks:

                st.error(
                    "No readable text found in the uploaded PDFs."
                )

            else:

                with st.spinner("Building Hybrid Search Index..."):

                    search_engine = HybridSearch(all_chunks)

                st.session_state.chunks = all_chunks

                st.session_state.search_engine = search_engine

                st.success(
                    f"Successfully processed {len(uploaded_files)} "
                    f"textbook(s) and {len(all_chunks)} text chunks!"
                )

        except Exception as error:

            st.error(f"PDF processing error: {error}")


# --------------------------------
# QUESTION ANSWERING / RETRIEVAL
# --------------------------------

st.divider()

st.header("2. Ask Electronics Questions")

if "search_engine" in st.session_state:

    question = st.text_input(
        "Enter your Electronics question",
        placeholder="Example: Explain Ohm's Law"
    )

    if st.button("Find Answer"):

        if question.strip():

            try:

                with st.spinner("Searching textbooks..."):

                    results = st.session_state.search_engine.search(
                        question,
                        top_k=5
                    )

                if results:

                    st.subheader("Relevant Textbook Content")

                    for index, result in enumerate(
                        results,
                        start=1
                    ):

                        with st.expander(
                            f"Result {index} | PDF Page {result['page']}"
                        ):

                            st.write(result["text"])

                            st.caption(
                                f"Textbook: {result['document']}"
                            )

                            st.caption(
                                f"PDF Page: {result['page']}"
                            )

                else:

                    st.warning(
                        "No relevant content found in the textbooks."
                    )

            except Exception as error:

                st.error(f"Search error: {error}")

        else:

            st.warning("Please enter a question.")

else:

    st.info(
        "Upload textbooks and build the index before searching."
    )


# --------------------------------
# OHM'S LAW CALCULATOR
# --------------------------------

st.divider()

st.header("3. Ohm's Law Numerical Calculator")

st.write(
    "Enter exactly two values to calculate the third value."
)

col1, col2, col3 = st.columns(3)

with col1:

    voltage = st.number_input(
        "Voltage (V)",
        min_value=0.0,
        value=0.0,
        key="voltage"
    )

with col2:

    current = st.number_input(
        "Current (A)",
        min_value=0.0,
        value=0.0,
        key="current"
    )

with col3:

    resistance = st.number_input(
        "Resistance (Ohms)",
        min_value=0.0,
        value=0.0,
        key="resistance"
    )


if st.button("Calculate Ohm's Law"):

    values = [
        voltage if voltage > 0 else None,
        current if current > 0 else None,
        resistance if resistance > 0 else None
    ]

    entered_values = sum(
        value is not None for value in values
    )

    if entered_values != 2:

        st.warning(
            "Please enter exactly two non-zero values."
        )

    else:

        result = ohms_law(
            voltage=values[0],
            current=values[1],
            resistance=values[2]
        )

        if "error" in result:

            st.error(result["error"])

        else:

            st.success("Calculation completed!")

            st.write(
                f"**Formula:** {result['formula']}"
            )

            st.metric(
                "Calculated Answer",
                f"{result['answer']:.4f} {result['unit']}"
            )


# --------------------------------
# SEARCH EVALUATION DASHBOARD
# --------------------------------

st.divider()

st.header("4. Search Evaluation Dashboard")

st.write(
    "Compare Vector Search and Hybrid Search "
    "using the verified test questions."
)


if "search_engine" in st.session_state:

    if st.button("Run Search Evaluation"):

        try:

            vector_result = evaluate_search(
                st.session_state.search_engine,
                TEST_QUESTIONS,
                "vector"
            )

            hybrid_result = evaluate_search(
                st.session_state.search_engine,
                TEST_QUESTIONS,
                "hybrid"
            )

            if vector_result["total"] == 0:

                st.warning(
                    "Evaluation is pending. Add verified expected "
                    "PDF page numbers in test_questions.py first."
                )

            else:

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Vector Search")

                    st.metric(
                        "Top-5 Hit Rate",
                        f"{vector_result['hit_rate']}%"
                    )

                    st.write(
                        f"Hits: {vector_result['hits']} / "
                        f"{vector_result['total']}"
                    )

                with col2:

                    st.subheader("Hybrid Search")

                    st.metric(
                        "Top-5 Hit Rate",
                        f"{hybrid_result['hit_rate']}%"
                    )

                    st.write(
                        f"Hits: {hybrid_result['hits']} / "
                        f"{hybrid_result['total']}"
                    )

                st.write(
                    f"Skipped questions: "
                    f"{hybrid_result['skipped']}"
                )

                st.caption(
                    "Evaluation results are based on verified "
                    "expected PDF page numbers."
                )

        except Exception as error:

            st.error(f"Evaluation error: {error}")

else:

    st.info(
        "Upload textbooks and build the index before evaluation."
    )


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Electronics Book Assistant | "
    "EDIO Labs AI & Research Internship Challenge | 2026"
)
