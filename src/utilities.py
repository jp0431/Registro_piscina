import numpy as np
import pandas as pd
import streamlit as st
import datetime
import pathlib
#import plotly.express as px
ARCHIVO = pathlib.Path("Data/registro_rutinas.csv")
def leer_df(ruta):
    if ruta[len(ruta)-4:] == ".csv":
        df = pd.read_csv(ruta, sep=';')
    elif ruta[len(ruta)-4:] == ".xlsx":
        df = pd.read_excel(ruta)
    return df
