from src.utilities import st, leer_df, px, ARCHIVO, pd
from src.rutinas import obtener_rutinas, obtener_tecnicas
def obtener_kpis(data):
    total_metros = data["Metros"].sum()
    total_sesiones = data["Fecha"].nunique()
    total_piscinas = data["Repeticiones"].sum()
    metros_mean = round(data.groupby("Fecha")["Metros"].sum().mean(),2)
    record_metros = data.groupby("Fecha")["Metros"].sum().max()
    try:
        fecha_record = data[data["Metros"] == data["Metros"].max()]["Fecha"].iloc[0]
    except:
        fecha_record = ""
    return total_metros, total_sesiones, total_piscinas, metros_mean, record_metros, fecha_record
def crear_graf(data, tipo_grafico, x, y, titulo):
    if tipo_grafico == "line":
        fig = px.line(data, x=x, y=y, title=titulo)
    elif tipo_grafico == "bar":
        fig = px.bar(data, x=x, y=y, title=titulo)
    else:
        raise ValueError("Tipo de gráfico no soportado")
    return fig
data = leer_df(ARCHIVO)

#### TODO: filtros dinamicos de rango de fechas, rutina y tecnica
st.set_page_config(
    page_title="Gestión de rutinas de natación",
    layout="wide"
)
st.title("🏊 ANÁLISIS DE ENTRENAMIENTOS")
st.subheader("Seguimiento de actividad y evolución deportiva")
# tecnicas = obtener_tecnicas()
# rutinas = obtener_rutinas()
rutinas = sorted(data["Rutina"].unique())
tecnicas = sorted(data["Técnica"].unique())
data_fil = data.copy()

data_fil["Fecha"] = pd.to_datetime(data_fil["Fecha"])
data_fil["Periodo_Mensual"] = data_fil["Fecha"].dt.to_period("M")
data_fil["Periodo_Semanal"] = data_fil["Fecha"].dt.to_period("W")
periodo_men  =data_fil.groupby("Periodo_Mensual").count().reset_index()["Periodo_Mensual"].unique()
periodo_sem = data_fil.groupby("Periodo_Semanal").count().reset_index()["Periodo_Semanal"].unique()

c1, c2,c3, c4 = st.columns(4)
with c1:
    periodo_mes_sel = st.multiselect("Mes", periodo_men, default=periodo_men)
with c2:
    periodo_sem_sel = st.multiselect("Semana", periodo_sem, default=periodo_sem)
with c3:
    #rutina_sel = st.selectbox("Rutina",["Todas"] + rutinas)
    rutina_sel = st.multiselect("Rutina",rutinas, default=rutinas)
with c4:
    #tecnic_sel = st.selectbox("Tecinca",["Todas"] + tecnicas)
    tecnic_sel = st.multiselect("Técnica",tecnicas, default=tecnicas)
data_fil = data_fil[data_fil["Periodo_Mensual"].isin(periodo_mes_sel)]
data_fil = data_fil[data_fil["Periodo_Semanal"].isin(periodo_sem_sel)]
data_fil = data_fil[data_fil["Rutina"].isin(rutina_sel)]
data_fil = data_fil[data_fil["Técnica"].isin(tecnic_sel)]
total_metros, total_sesiones, total_piscinas, metros_mean, record_metros,fecha_record = obtener_kpis(data_fil)
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Distancia total", total_metros)
with col2:
    st.metric("Nº de sesiones", total_sesiones)
with col3:
    st.metric("Nº de piscinas", total_piscinas)
with col4:
    st.metric("Promedio de metros", metros_mean)
with col5:
    st.metric("Record de metros", record_metros)
    st.write(f"{fecha_record}")

grafico_metros_dia = crear_graf(data_fil.groupby("Fecha")["Metros"].sum().reset_index(), "line", "Fecha", "Metros", "Total de metros realizados por día")
grafico_metros_tecnica = crear_graf(data_fil.groupby("Técnica")["Metros"].sum().reset_index(), "bar", "Técnica", "Metros", "Total de metros realizados por técnica")
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(grafico_metros_dia)
with c2:
    st.plotly_chart(grafico_metros_tecnica)      
# tab1, tab2 = st.tabs(["Metros x día", "metros x piscina"])
# with tab1:
#     st.title("Gráfico de metros realizados por día")
#     st.plotly_chart(grafico_metros_dia)
# with tab2:
#     st.title("Gráfico de metros realizados por técnica")
#     st.plotly_chart(grafico_metros_tecnica)


st.write("Pagina en construcción")
