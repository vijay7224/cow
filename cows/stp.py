import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from PIL import Image
import joblib

st.set_page_config(page_title="Animal Breed Classification", page_icon=":cow:", layout="centered")

# Load model
model = load_model("model.h5")
model1=load_model("model1.h5")


class_labels = ['class1','class2','class3','class4','class5','class6','class7','class8','class9']

st.sidebar.markdown(f"# :orange[🐄 Animal Breed Classification]")
option=st.sidebar.selectbox("SELECT", ["Cows","Buffaloes","Enter_details"])



if option=="Buffaloes":
    st.markdown(f"# :red[Buffalo Breed Classification]")
    st.sidebar.markdown(f"### :red[ENTER THE INPUT METHOD]")
    chose=st.sidebar.radio("",("Upload","Camera"))
    if chose=="Upload":
     file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])
    else:
     file=st.camera_input("Take a picture")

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
            pt="Nili_Ravi"
            st.image(img, caption="Uploaded Image",width=500)
            st.markdown(f"### :blue[INFORMATION FOR Nili_Ravi]")
            with st.expander("More Info"):
                st.markdown(f" :orange[1 ORIGIN  -->  The Nili-Ravi is a breed of domestic water buffalo (Bubalus bubalis) originating in the Punjab region of Pakistan and India]") 
                st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 525–600 kg]")
                st.markdown(f" :orange[3 Color & appearance  -->  Black with white markings on the face, legs and tail]")  
                st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 135 cm]")
                st.divider()
                st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 18-20 years]")
                st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 8-12 liters/day]")
                st.markdown(f" :orange[7 AVERAGE PRICE  -->  1.5-2 Lakh INR]")
        elif qp=="class4":
            st.markdown(f"### :orange[Breed : Murrah]")
            pt="Murrah"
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
            pt="Jaffarabadi"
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
            pt="Banni"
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
            pt="Surti"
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
            pt="Mehsana"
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
            pt="Nagpuri"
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
         # ---- Recommendation System ----
        dataset=joblib.load("data")
        simar=joblib.load("simar")
        st.markdown("## :green[Similar Breeds:]")
        

        def recom(animal):
                index=dataset[dataset["TITLE"]==animal].index[0]
                d=sorted(list(enumerate(simar[index])),reverse=True,key=lambda x:x[1])[1:4]
                name,poster=[],[]
                for i in d:
                    name.append(dataset.iloc[i[0]].TITLE)
                    poster.append(dataset.iloc[i[0]].POSTER)
                return name,poster
        
        name,poster=recom(pt)
        col1, col2, col3 = st.columns(3)
        
        with col1:
                st.text(name[0])
                st.image(poster[0],width=200)
                st.markdown(f"##### :blue[INFORMATION FOR {name[0]}]") 
                with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[0]]
                     st.markdown(f'###### :blue[ORIGIN]: {data["ORIGIN"].values[0]}')
                     st.markdown(f'###### :blue[AVERAGE HEIGHT]: {data["AVERAGE HEIGHT"].values[0]}')
                     st.markdown(f'###### :blue[AVERAGE LIFE SPAN]: {data["AVERAGE LIFE SPAN"].values[0]}')
                     st.markdown(f'###### :blue[AVERAGE MILK BY DAY]: {data["AVERAGE MILK"].values[0]}') 
                     st.markdown(f'###### :blue[AVERAGE PRICE]: {data["AVERAGE PRICE"].values[0]}')

        with col2:
                st.text(name[1])
                st.image(poster[1],width=200)
                st.markdown(f"##### :blue[INFORMATION FOR {name[1]}]") 
                with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[1]]
                     st.markdown(f'###### :blue[ORIGIN]: {data["ORIGIN"].values[0]}') 
                     st.markdown(f'###### :blue[AVERAGE HEIGHT]: {data["AVERAGE HEIGHT"].values[0]}')
                     st.markdown(f'###### :blue[AVERAGE LIFE SPAN]: {data["AVERAGE LIFE SPAN"].values[0]}')
                     st.markdown(f'###### :blue[AVERAGE MILK BY DAY]: {data["AVERAGE MILK"].values[0]}') 
                     st.markdown(f'###### :blue[AVERAGE PRICE]: {data["AVERAGE PRICE"].values[0]}')
 
                
        with col3: 
                st.text(name[2])
                st.image(poster[2],width=200)
                st.markdown(f"##### :blue[INFORMATION FOR {name[2]}]") 
                with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[2]]
                     st.markdown(f"###### :blue[ORIGIN]: {data['ORIGIN'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE HEIGHT]: {data['AVERAGE HEIGHT'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE LIFE SPAN]: {data['AVERAGE LIFE SPAN'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE MILK BY DAY]: {data['AVERAGE MILK'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE PRICE]: {data['AVERAGE PRICE'].values[0]}")
        st.data_editor(dataset)
        
        
else:
        class_labels = ['class1','class2','class3','class4','class5','class6','class7',"class8"]
        st.markdown(f"# :red[Cow Breed Classification]")
        st.sidebar.markdown(f"### :red[ENTER  INPUT METHOD ]")
        chose=st.sidebar.radio("",("Upload","Camera"))
        if chose=="Upload":
         file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])
        else:
         file=st.camera_input("Take a picture")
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
                st.write(qp)
                if qp=="class1":
                     st.markdown(f"### :orange[Breed : Gir]")
                     pt="GIR"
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
                elif qp=="class8":
                     st.markdown(f"### :orange[Breed : Sahiwal]")
                     pt="Sahiwal"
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
                elif qp=="class3":
                    st.markdown(f"### :orange[Breed : Hariana]")
                    st.image(img, caption="Uploaded Image",width=500)
                    pt="Hariana"
                    st.markdown(f"### :blue[INFORMATION FOR HARIANA]")
                    with st.expander("More Info"):
                         st.markdown(f" :orange[1 ORIGIN  -->  The Hariana is a breed of Zebu cow (Bos indicus) originating in the Haryana region of India.]") 
                         st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                         st.markdown(f" :orange[3 Color & appearance  -->  White or light grey color with short horns]")  
                         st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                         st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                         st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 8-12 liters/day]")
                         st.markdown(f" :orange[7 AVERAGE PRICE  -->  80,000-1.2 Lakh INR]")
                elif qp=="class2":
                    st.markdown(f"### :orange[Breed : Guernsey]")
                    pt="Guernsey"
                    st.image(img, caption="Uploaded Image",width=500)
                    st.markdown(f"### :blue[INFORMATION FOR GUERNSEY]")
                    with st.expander("More Info"):
                         st.markdown(f" :orange[1 ORIGIN  -->  The Guernsey is a breed of dairy cattle originating from the Channel Island of Guernsey.]") 
                         st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 450–500 kg]")
                         st.markdown(f" :orange[3 Color & appearance  -->  Fawn or reddish-brown color with white markings]")  
                         st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 140 cm]")
                         st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                         st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 12-16 liters/day]")
                         st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")  
                elif qp=="class4":
                    st.markdown(f"### :orange[Breed : Jersey]")
                    pt="Jersey"
                    st.image(img, caption="Uploaded Image",width=500)
                    st.markdown(f"### :blue[INFORMATION FOR JERSEY]")
                    with st.expander("More Info"):
                         st.markdown(f" :orange[1 ORIGIN  -->  The Jersey is a breed of dairy cattle originating from the Channel Island of Jersey.]") 
                         st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 400–500 kg]")
                         st.markdown(f" :orange[3 Color & appearance  -->  Light brown or fawn color with white markings]")  
                         st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 130 cm]")
                         st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                         st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 10-15 liters/day]")
                         st.markdown(f" :orange[7 AVERAGE PRICE  -->  80,000-1.2 Lakh INR]")
                elif qp=="class5":
                    st.markdown(f"### :orange[Breed : Krishna_Valley]")
                    pt="Krishna_Valley"
                    st.image(img, caption="Uploaded Image",width=500)
                    st.markdown(f"### :blue[INFORMATION FOR KRISHNA_VALLEY]")
                    with st.expander("More Info"):
                         st.markdown(f" :orange[1 ORIGIN  -->  The Krishna Valley is a breed of draught cattle originating in the Krishna River valley of Maharashtra, India.]") 
                         st.markdown(f" :orange[2 AVERAGE WEIGHT  --> 500–600 kg]")
                         st.markdown(f" :orange[3 Color & appearance  -->  Grey or white color with long, curved horns]")  
                         st.markdown(f" :orange[4 AVERAGE HEIGHT  --> 140 cm]")
                         st.markdown(f" :orange[5 AVERAGE LIFE SPAN  --> 15-18 years]")
                         st.markdown(f" :orange[6 AVERAGE MILK PRODUCTION DAY  --> 8-12 liters/day]")
                         st.markdown(f" :orange[7 AVERAGE PRICE  -->  1-1.5 Lakh INR]")
                dataset=joblib.load("data")
                simar=joblib.load("simar")
                st.markdown("## :green[Similar Breeds:]")

                def recom(animal):
                    index=dataset[dataset["TITLE"]==animal].index[0]
                    d=sorted(list(enumerate(simar[index])),reverse=True,key=lambda x:x[1])[1:4]
                    name,poster=[],[]
                    for i in d:
                      name.append(dataset.iloc[i[0]].TITLE)
                      poster.append(dataset.iloc[i[0]].POSTER)
                    return name,poster
        
                name,poster=recom(pt)
                col1, col2, col3 = st.columns(3)
        
                with col1:
                  st.text(name[0])
                  st.image(poster[0],width=400)
                  st.markdown(f"##### :blue[INFORMATION FOR {name[0]}]") 
                  with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[0]]
                     st.markdown(f"###### :blue[ORIGIN]: {data['ORIGIN'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE HEIGHT]: {data['AVERAGE HEIGHT'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE LIFE SPAN]: {data['AVERAGE LIFE SPAN'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE MILK BY DAY]: {data['AVERAGE MILK'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE PRICE]: {data['AVERAGE PRICE'].values[0]}")

                with col2:
                 st.text(name[1])
                 st.image(poster[1],width=300)
                 st.markdown(f"##### :blue[INFORMATION FOR {name[1]}]") 
                 with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[1]]
                     st.markdown(f"###### :blue[ORIGIN]: {data['ORIGIN'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE HEIGHT]: {data['AVERAGE HEIGHT'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE LIFE SPAN]: {data['AVERAGE LIFE SPAN'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE MILK BY DAY]: {data['AVERAGE MILK'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE PRICE]: {data['AVERAGE PRICE'].values[0]}")
 
                
                with col3: 
                 st.text(name[2])
                 st.image(poster[2],width=300)
                 st.markdown(f"##### :blue[INFORMATION FOR {name[2]}]") 
                 with st.expander("More Info"):
                     data=dataset[dataset["TITLE"]==name[2]]
                     st.markdown(f"###### :blue[ORIGIN]: {data['ORIGIN'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE HEIGHT]: {data['AVERAGE HEIGHT'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE LIFE SPAN]: {data['AVERAGE LIFE SPAN'].values[0]}")
                     st.markdown(f"###### :blue[AVERAGE MILK BY DAY]: {data['AVERAGE MILK'].values[0]}") 
                     st.markdown(f"###### :blue[AVERAGE PRICE]: {data['AVERAGE PRICE'].values[0]}")
