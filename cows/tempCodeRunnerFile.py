import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image

# Load model
model = load_model("model.h5")
model1=load_model("model1.h5")


class_labels = ['class1','class2','class3','class4','class5','class6','class7','class8','class9']

st.sidebar.title("🐄 Animal Breed Classification")
option=st.sidebar.selectbox("SELECT", ["Cows","Buffaloes"])
if option=="Buffaloes":
    st.title("Buffalo Breed Classification")
    file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])

    if file is not None:
    
       img = Image.open(file).convert('RGB')
       #st.image(img, caption="Uploaded Image", use_column_width=True)

    # Preprocess image
       img = img.resize((224, 224))
       img_array = image.img_to_array(img)
       img_array = np.expand_dims(img_array, axis=0) / 255.0

    if st.button("Predict"):
        predictions = model.predict(img_array)
        class_index = np.argmax(predictions)
        predict= np.max(predictions) * 100
        qp=class_labels[class_index]
        if qp=="class6":
            st.markdown(f"### :orange[Breed : Nili_Ravi]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Nili_Ravi]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Nili-Ravi is a breed of domestic water buffalo (Bubalus bubalis) originating in the Punjab region of Pakistan and India]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 525–600 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Black with white markings on the face, legs and tail]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 135 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 8-12 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  1.5-2 Lakh INR]")
        elif qp=="class4":
            st.markdown(f"### :orange[Breed : Murrah]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Murrah]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Murrah is a breed of water buffalo (Bubalus bubalis) from the Haryana and Punjab regions of India.]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 450–750 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Jet black color with tightly curled horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 7-15 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  1.5-2 Lakh INR]")
        elif qp=="class2":
            st.markdown(f"### :orange[Breed : Jaffarabadi]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Jaffarabadi]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Jafarabadi buffalo is a breed of domestic water buffalo (Bubalus bubalis) originating in the Gujarat region of India.]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 450–600 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Black or brownish black color with short horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 135 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 6-10 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")
        elif qp=="class5":
            st.markdown(f"### :orange[Breed : Banni]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Banni]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Banni buffalo is a breed of domestic water buffalo (Bubalus bubalis) originating in the Kutch region of Gujarat, India.]")
            
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Silver-grey to dark grey color with long, flat horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 5-8 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  80,000-1.2 Lakh INR]")
        elif qp=="class7":
            st.markdown(f"### :orange[Breed : Surti]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Surti]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Surti is a breed of domestic water buffalo (Bubalus bubalis) originating in the Surat district of Gujarat, India.]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Silver-grey to dark grey color with short, flat horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 125 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 4-7 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  80,000-1.2 Lakh INR]")
        elif qp=="class3":
            st.markdown(f"### :orange[Breed : Mehsana]")
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Mehsana]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Mehsana is a breed of domestic water buffalo (Bubalus bubalis) originating in the Mehsana district of Gujarat, India.]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 450–600 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Black or brownish black color with short horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 135 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 6-10 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")
        elif qp=="class8":
            st.markdown(f"### :orange[Breed : Nagpuri]")
            st.image(img, caption="Uploaded Image",width=500)  
            st.markdown(f"### :blue[INFORMATION FOR Nagpuri]")  
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Nagpuri is a breed of domestic water buffalo (Bubalus bubalis) originating in the Vidarbha region of Maharashtra, India.]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Black or brownish black color with long, flat horns]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 5-8 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  80,000-1.2 Lakh INR]")
    else:
        class_labels = ['class1','class2','class3','class4','class5','class6','class7']
        st.title("Cow Breed Classification")
        file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])
        if file is not None:
    
           img = Image.open(file).convert('RGB')
           #st.image(img, caption="Uploaded Image", use_column_width=True)
        
           img = img.resize((224, 224))
           img_array = image.img_to_array(img)
           img_array = np.expand_dims(img_array, axis=0) / 255.0
           if st.button("Predict"):
                predictions = model1.predict(img_array)
                class_index = np.argmax(predictions)
                predict= np.max(predictions) * 100
                qp=class_labels[class_index]
                if qp=="class1":
                     st.markdown(f"### :orange[Breed : Gir]")
                     st.image(img, caption="Uploaded Image",width=500)
                     st.markdown(f"### :blue[INFORMATION FOR GIR]")
                     with st.expander("More Info"):
                          st.markdown(f" :orange[1 ORIGIN  -->  The Gir is a breed of cattle originating in the Gir forests of Gujarat, India.]") 
                          st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–600 kg]")
                          st.markdown(f" :orange[3 Color & appearance  -->  Red and white or speckled color with long, curved horns]")  
                          st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 135 cm]")
                          st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                          st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 10-15 liters/day]")
                          st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")
                elif qp=="class2":
                     st.markdown(f"### :orange[Breed : Sahiwal]")
                     st.image(img, caption="Uploaded Image",width=500)
                     st.markdown(f"### :blue[INFORMATION FOR SAHIWAL]")
                     with st.expander("More Info"):
                          st.markdown(f" :orange[1 ORIGIN  -->  The Sahiwal is a breed of Zebu cow (Bos indicus) originating in the Punjab region of Pakistan and India.]") 
                          st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                          st.markdown(f" :orange[3 Color & appearance  -->  Reddish-brown color with short horns]")  
                          st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                          st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                          st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY --> 10-15 liters/day]")
                          st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")
                
