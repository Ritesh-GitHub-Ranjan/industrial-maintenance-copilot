import streamlit as st
import requests


API_URL = "http://localhost:8000"


st.set_page_config(
    page_title="Industrial Maintenance Copilot",
    layout="wide"
)


st.title("Industrial Maintenance Copilot")


# =========================
# Upload Section
# =========================

st.subheader("Upload PDF Documents")


uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)


if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    try:

        response = requests.post(
            f"{API_URL}/upload-documents",
            files=files
        )

        if response.status_code == 200:

            data = response.json()

            st.success(
                data["message"]
            )

            st.info(
                f"Chunks Created: {data['chunks']}"
            )

        else:

            st.error(
                f"Upload Failed: {response.text}"
            )

    except Exception as e:

        st.error(
            f"Connection Error: {str(e)}"
        )


st.divider()


# =========================
# Question Section
# =========================

st.subheader("Ask Questions")


question = st.text_input(
    "Ask a maintenance question"
)


if st.button("Ask"):

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            response = requests.post(
                f"{API_URL}/ask",
                json={
                    "question": question
                }
            )

            if response.status_code == 200:

                data = response.json()

                st.subheader("Answer")

                st.write(data["answer"])

                st.subheader("Sources")

                for source in data["sources"]:

                    st.write(f"- {source}")

            else:

                st.error(
                    f"Backend Error: {response.text}"
                )

        except Exception as e:

            st.error(
                f"Connection Error: {str(e)}"
            )