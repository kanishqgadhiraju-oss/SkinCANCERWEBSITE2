import streamlit as st
from PIL import Image

# -------------------------------
# BACKGROUND AND STYLING
# -------------------------------
st.markdown(
    """
    <style>
    /* Background color */
    body {
        background-color: #f0f8ff;  /* Light blue */
    }

    /* Add padding around the content */
    .block-container {
        padding: 2rem 5rem;
    }

    /* Title and header colors */
    h1, h2, h3 {
        color: #2E8B57;  /* Dark green */
    }

    /* Optional: change text color */
    p {
        color: #000000;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# TITLE
# -------------------------------
st.title("Skin Cancer Detection AI")
st.write("Science Fair Demo: Upload a skin image below:")

# -------------------------------
# SECTION 1: UPLOAD IMAGE
# -------------------------------
st.header("Upload Your Image")
uploaded_file = st.file_uploader("Choose a skin image", type=["jpg", "png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Placeholder for AI predictions
    st.write("Risk Level: [Prediction will appear here]")
    st.write("Advice: [Advice will appear here]")

st.markdown("---")  # horizontal line separator

# -------------------------------
# SECTION 2: ABOUT THE PROJECT
# -------------------------------
st.header("About This Project")
st.write(
    """
    This demo shows how AI can detect skin cancer (Malignant vs Benign).  
    Right now, the AI predictions are not active, but the website is fully prepared 
    to add AI functionality later.
    """
)
