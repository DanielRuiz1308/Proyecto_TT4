
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado de la aplicación
st.header('Análisis de anuncios de venta de coches')

# Botón para construir un histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Distribución del kilometraje de los vehículos')

    fig = go.Figure(data=[
        go.Histogram(x=car_data['odometer'])
    ])

    fig.update_layout(
        title='Distribución del kilometraje',
        xaxis_title='Kilometraje',
        yaxis_title='Cantidad de vehículos'
    )

    st.plotly_chart(fig, use_container_width=True)


# Botón para construir un gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Relación entre el año del vehículo y su precio')

    fig = go.Figure(data=[
        go.Scatter(
            x=car_data['model_year'],
            y=car_data['price'],
            mode='markers'
        )
    ])

    fig.update_layout(
        title='Precio de los vehículos según su año',
        xaxis_title='Año del modelo',
        yaxis_title='Precio en dólares'
    )

    st.plotly_chart(fig, use_container_width=True)
