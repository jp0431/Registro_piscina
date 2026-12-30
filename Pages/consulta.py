from utilities import st, datetime, pd, leer_df
from rutinas import obtener_rutinas, mostrar_rutina, registrar_rutina, st_agregar_tecnica, obtener_tecnicas, dict_rutinas
from app import rutinas

def obtener_fechas_rutina(archivo):
    archivo = archivo.sort_values(by="Fecha", ascending=True)
    fechas = archivo["Fecha"].unique()
    
    return fechas
def obtener_proxima_rutina(archivo):
    ultima_rutina = archivo.sort_values(by="Fecha", ascending=False).iloc[0]["Rutina"]
    dict_rutinas_next = {"Rutina Tren Superior": "Rutina Tren Inferior", "Rutina Tren Inferior": "Rutina Cuerpo Completo", "Rutina Cuerpo Completo": "Rutina Tren Superior"}
    proxima_rutina = dict_rutinas_next.get(ultima_rutina, "Rutina Tren Superior")
    proxima_rutina_tecnicas = dict_rutinas[proxima_rutina][proxima_rutina]
    return proxima_rutina, proxima_rutina_tecnicas
st.title("CONSULTA DE RUTINAS")
archivo = leer_df("Data/registro_rutinas.csv")
fechas = obtener_fechas_rutina(archivo)
st.write("Selecciona la fecha para consultar las rutinas realizadas")
fecha_seleccionada = st.selectbox("Selecciona una fecha", fechas, index=0, placeholder="Selecciona una fecha...")
if fecha_seleccionada:
    archivo = leer_df("Data/registro_rutinas.csv")
    archivo_filtrado = archivo[archivo["Fecha"] == fecha_seleccionada]
    metros = archivo_filtrado["Metros"].sum()
    if not archivo_filtrado.empty:
        st.write(f"Rutinas realizadas el día {fecha_seleccionada}:")
        rutina_realizada = archivo_filtrado["Rutina"].unique()
        st.write(f"{rutina_realizada[0]}")
        tecnicas = archivo_filtrado[["Técnica", "Repeticiones", "Metros"]]
        for index, rows in archivo_filtrado.iterrows():
            st.write(f"- Técnica: {rows['Técnica']}, Repeticiones: {rows['Repeticiones']}, Metros: {rows['Metros']}")
        st.write(f"Total de metros realizados el día {fecha_seleccionada}: {metros} metros")
    else:
        st.write(f"No se han registrado rutinas para el día {fecha_seleccionada}.")
st.title("PRÓXIMA RUTINA A REALIZAR")
proxima_rutina, proxima_rutina_tecnicas = obtener_proxima_rutina(archivo)
st.write(f"La próxima rutina a realizar es: {proxima_rutina}")
repeticiones_totales = sum(proxima_rutina_tecnicas.values())
metros_totales = repeticiones_totales * 25
for tecnica, repeticiones in proxima_rutina_tecnicas.items():
    st.write(f"- Técnica: {tecnica}, Repeticiones: {repeticiones}")
st.write(f"Total de repeticiones: {repeticiones_totales}")
st.write(f"Total de metros a realizar: {metros_totales} metros")