import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import joblib

# =======================
# Load Models (After Login)
# =======================
model = None
model1 = None

# =======================
# Load Dataset & Similarity (Global)
# =======================
dataset = joblib.load("data")
simar = joblib.load("simar")

# =======================
# Login
# =======================
st.title("🔐 Login Page")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "1234":
        st.success("✅ Login Successful!")
        model = load_model("model.h5")      # Buffalo model
        model1 = load_model("model1.h5")    # Cow model
    else:
        st.error("❌ Invalid Credentials")

# =======================
# Global Styling
# =======================
st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #f8f9fa;
    border-right: 2px solid #e3e3e3;
}
h1, h2, h3 { font-family: 'Segoe UI', sans-serif; font-weight: 600; color: #2c3e50; }
.streamlit-expanderHeader { background-color: #ffedcc !important; font-weight: bold !important; color: #e67e22 !important; }
.prediction { background-color: #eafaf1; padding: 12px; border-radius: 10px; font-size: 18px; font-weight: bold; color: #27ae60; text-align: center; border: 2px solid #27ae60; margin-bottom: 20px; }
.info-box { background: linear-gradient(135deg, #fff3e0, #ffe0b2); padding: 15px; border-radius: 12px; margin-top: 15px; box-shadow: 0px 4px 12px rgba(0,0,0,0.1); }
.breed-card { background: #ffffff; padding: 12px; border-radius: 15px; text-align: center; box-shadow: 0px 3px 10px rgba(0,0,0,0.15); transition: transform 0.2s ease-in-out; }
.breed-card:hover { transform: scale(1.05); }
</style>
""", unsafe_allow_html=True)

# =======================
# Helper Functions
# =======================
def preprocess_image(file):
    img = Image.open(file).convert('RGB')
    img = img.resize((224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0
    return img, img_array

def show_prediction(qp, pt, img, breed_info):
    st.markdown(f'<div class="prediction">✅ Predicted Breed: {pt}</div>', unsafe_allow_html=True)
    st.image(img, caption=f"Uploaded Image - {pt}", width=500)

    st.markdown(f"### :blue[INFORMATION FOR {pt}]")
    with st.expander("More Info"):
        st.markdown(f"""
            <div class="info-box">
                <p><b>1. Origin:</b> {breed_info['origin']}</p>
                <p><b>2. Average Weight:</b> {breed_info['weight']}</p>
                <p><b>3. Color & Appearance:</b> {breed_info['color']}</p>
                <p><b>4. Average Height:</b> {breed_info['height']}</p>
                <p><b>5. Life Span:</b> {breed_info['lifespan']}</p>
                <p><b>6. Milk Production:</b> {breed_info['milk']}</p>
                <p><b>7. Price:</b> {breed_info['price']}</p>
            </div>
        """, unsafe_allow_html=True)

def recom(animal):
    index = dataset[dataset["TITLE"] == animal].index[0]
    d = sorted(list(enumerate(simar[index])), reverse=True, key=lambda x: x[1])[1:4]
    name, poster = [], []
    for i in d:
        name.append(dataset.iloc[i[0]].TITLE)
        poster.append(dataset.iloc[i[0]].POSTER)
    return name, poster

def show_recommendations(pt):
    name, poster = recom(pt)
    col1, col2, col3 = st.columns(3)
    for idx, col in enumerate([col1, col2, col3]):
        with col:
            st.markdown(f"""
                <div class="breed-card"><h4>{name[idx]}</h4></div>
            """, unsafe_allow_html=True)
            st.image(poster[idx], width=200)
            with st.expander(f"More Info about {name[idx]}"):
                data = dataset[dataset["TITLE"] == name[idx]]
                st.markdown(f"###### :blue[ORIGIN]: {data['ORIGIN'].values[0]}")
                st.markdown(f"###### :blue[HEIGHT]: {data['AVERAGE HEIGHT'].values[0]}")
                st.markdown(f"###### :blue[LIFE SPAN]: {data['AVERAGE LIFE SPAN'].values[0]}")
                st.markdown(f"###### :blue[MILK BY DAY]: {data['AVERAGE MILK'].values[0]}")
                st.markdown(f"###### :blue[PRICE]: {data['AVERAGE PRICE'].values[0]}")

# =======================
# Sidebar + Main Logic
# =======================
if model and model1:   # run only after login success
    st.sidebar.markdown(f"# :orange[🐄 Animal Breed Classification]")
    option = st.sidebar.selectbox("Select Category", ["Cows", "Buffaloes"])

    if option == "Buffaloes":
        st.title("🐃 Buffalo Breed Classification")
        file = st.file_uploader("Upload a Buffalo Image", type=["jpg", "png", "jpeg"])
        if file:
            img, img_array = preprocess_image(file)
            if st.button("Predict Buffalo Breed"):
                predictions = model.predict(img_array)
                class_index = np.argmax(predictions)
                qp = ['class1','class2','class3','class4','class5','class6','class7','class8','class9'][class_index]

                if qp == "class6":
                    breed_info = {
                        "origin": "Punjab region of Pakistan and India",
                        "weight": "525–600 kg",
                        "color": "Black with white markings",
                        "height": "135 cm",
                        "lifespan": "18–20 years",
                        "milk": "8–12 liters/day",
                        "price": "1.5–2 Lakh INR"
                    }
                    show_prediction(qp, "Nili Ravi", img, breed_info)
                    show_recommendations("Nili_Ravi")

    else:
        st.title("🐄 Cow Breed Classification")
        file = st.file_uploader("Upload a Cow Image", type=["jpg", "png", "jpeg"])
        if file:
            img, img_array = preprocess_image(file)
            if st.button("Predict Cow Breed"):
                predictions = model1.predict(img_array)
                class_index = np.argmax(predictions)
                qp = ['class1','class2','class3','class4','class5','class6','class7','class8'][class_index]

                if qp == "class1":
                    breed_info = {
                        "origin": "Gir forests of Gujarat, India",
                        "weight": "400–600 kg",
                        "color": "Red and white or speckled",
                        "height": "135 cm",
                        "lifespan": "15–18 years",
                        "milk": "10–15 liters/day",
                        "price": "1–1.5 Lakh INR"
                    }
                    show_prediction(qp, "Gir", img, breed_info)
                    show_recommendations("GIR")
