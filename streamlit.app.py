import streamlit as st
import pandas as pd
import pickle
with open('classifier.pkl','rb')as f:
          model=pickle.load(f)
st.title("weather classification")
temperature=st.number_input(label="Temperature")
humidity=st.number_input(label="Humidity")
windspeed=st.number_input(label="Wind Speed")
precipitation=st.number_input(label="Precipitation")
cloudcover=st.selectbox(label='cloud cover', options=['overcast','partly cloudy', 'clear', 'cloudy'])
AtmosphericPressure=st.number_input(label="Atmospheric Pressure")
UVindex=st.number_input(label="UV Index")
Season=st.selectbox(label='Season',options=['Winter', 'Spring', 'Autom', 'Summer'])
Visibility=st.number_input(label="Visibility")
Location=st.selectbox(label="location",options=['inland','mountain','coastal'])
#Map categorical inputs to numerical values  
cloud_cover_map={'overcast':0,'partly cloudly':1, 'clear':2}
season_map={'Winter':0,'Spring':1,'Autom':2,'Summer':3}
location_map={'inland':0,'mountain':1,'coastal':2}

#Create feature array
features=[[
        temperature,
        humidity,
        windspeed,
        precipitation,
        cloud_cover_map[cloudcover],
        AtmosphericPressure,
        UVindex,
        season_map[Season],
        Visibility,
        location_map[Location]
]]
#predict button
if st.button('Classify Weather'):
        prediction = model.predict(features)
        if prediction[0]==0:
            st.success(f"Weather Classification is Rainy")
        elif prediction[0]==1:
               st.success(f"Weather Classificatio is cloudy")
        elif prediction[0]==2:
               st.success(f"Weather Classifation is sunny")
        else:
               st.success(f"Weather Classification is snowy")