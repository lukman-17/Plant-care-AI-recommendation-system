import streamlit as st
from PIL import Image

from models.vision_model import identify_plant
from services.rag_service import retrieve_plant_context
from services.care_recommendation import generate_care_recommendation

# -------------------------
# Streamlit Page Config
# -------------------------
st.set_page_config(
    page_title="AI Plant Care Assistant",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 AI Plant Care Assistant")
st.write("Upload a plant image to receive AI-powered watering recommendations and plant care advice.")

# -------------------------
# Image Upload
# -------------------------
uploaded_file = st.file_uploader(
    "Upload Plant Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Plant", width=350)

    if st.button("Identify Plant"):

        # -------------------------
        # Step 1 : Identify Plant
        # -------------------------
        with st.spinner("🔍 Identifying Plant..."):
            plant = identify_plant(image)

        # -------------------------
        # Step 2 : Retrieve Research
        # -------------------------
        with st.spinner("📚 Searching Research Papers..."):
            context = retrieve_plant_context(
                plant["scientific_name"]
            )

        # -------------------------
        # Step 3 : Generate Care Advice
        # -------------------------
        with st.spinner("🤖 Generating Care Recommendations..."):
            care = generate_care_recommendation(
                plant["plant_name"],
                plant["scientific_name"],
                context
            )

        # =====================================================
        # Display Results
        # =====================================================

        st.success("🌿 Plant Identified Successfully")

        st.subheader(plant["plant_name"])

        col1, col2 = st.columns(2)

        with col1:
            st.write("### Scientific Name")
            st.write(plant["scientific_name"])

        with col2:
            st.write("### Confidence")
            st.write(plant["confidence"])

        st.divider()

        # =====================================================
        # Water Recommendation
        # =====================================================

        st.header("💧 Water Recommendation")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Needs Water",
                care["watering"]["needs_water"]
            )

            st.metric(
                "Water Requirement",
                care["watering"]["water_requirement"]
            )

            st.metric(
                "Water Amount",
                care["watering"]["water_amount"]
            )

        with col2:

            st.metric(
                "Watering Frequency",
                care["watering"]["watering_frequency"]
            )

            st.metric(
                "Best Time",
                care["watering"]["best_time"]
            )

            water_level = int(
                str(care["watering"]["water_level"]).replace("%", "")
            )

            st.write("### Water Level")

            st.progress(water_level)

            st.write(f"{water_level}%")

        st.info(care["watering"]["reason"])

        st.divider()

        # =====================================================
        # Care Advice
        # =====================================================

        st.header("🌱 Plant Care Advice")

        for tip in care["care_advice"]:
            st.success(tip)