import pandas as pd
import plotly.express as px
import streamlit as st
import nbformat as nb

df_vehicles_us = pd.read_csv('c:/Users/PC/vehicles_env/vehicles_us.csv')
df_vehicles_us.info(show_counts=True)
print(df_vehicles_us.columns)
print(df_vehicles_us.head(10))
print(df_vehicles_us.duplicated().sum())
print( df_vehicles_us['model_year'].isna().sum())
print( df_vehicles_us['is_4wd'].isna().sum())
print(df_vehicles_us.describe())

st.header('Aplicación para construcción de gráficos por ventas de coches en USA')

hist_button = st.button('Construir histograma') 
     
if hist_button: 
         
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
         
         
    fig = px.histogram(df_vehicles_us, x="odometer", color_discrete_sequence=["royalblue"])
     
         
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Construir una dispersión') 
     
if scatter_button: 
         
    st.write('Creación de uan dispersión para el conjunto de datos de anuncios de venta de coches')
         
         
    fig = px.scatter(df_vehicles_us, x="odometer", y="price", color_discrete_sequence=["cyan"]) 
         
    st.plotly_chart(fig, use_container_width=True)

build_bar_graph = st.checkbox('Construir un gráficos de barras')

if build_bar_graph:
    
    st.write('Construir un gráfico de barras para modelo vs precio')

    fig = px.bar(df_vehicles_us, x="model", y="price", color_discrete_sequence=["cyan"]) 
         
    st.plotly_chart(fig, use_container_width=True)

