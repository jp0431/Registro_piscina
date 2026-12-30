from utilities import st, datetime
from rutinas import obtener_rutinas, mostrar_rutina, registrar_rutina, st_agregar_tecnica, obtener_tecnicas
from app import rutinas

st.title("App gestión rutinas de natación")
st.write("Aplicación para gestionar rutinas de natación de la semana")
if st.session_state.pop("rutina_registrada", False):
    st.success("Rutina registrada correctamente")

if "tecnicas_extra" not in st.session_state:
    st.session_state.tecnicas_extra = []

if "contador_tecnicas" not in st.session_state:
    st.session_state.contador_tecnicas = 0


    
def st_agregar_tecnica():
    st.session_state.tecnicas_extra.append(
        st.session_state.contador_tecnicas
    )
    st.session_state.contador_tecnicas += 1

#rutinas = obtener_rutinas()
seleccion = st.selectbox(
    "Elige una rutina",
    rutinas,
    index=0,
    placeholder="Selecciona una rutina...",


)
if seleccion:
    mostrar_rutina(seleccion)