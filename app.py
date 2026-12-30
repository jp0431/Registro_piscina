from src.utilities import st, datetime
from src.rutinas import obtener_rutinas, mostrar_rutina, registrar_rutina, st_agregar_tecnica, obtener_tecnicas
rutinas = obtener_rutinas()
home = st.Page("Pages/info_ruti.py", title="Información de rutinas")
registro = st.Page("Pages/regis_ruti.py", title="Registro de rutinas")
consulta = st.Page("Pages/consulta.py", title="Consulta de rutinas")
analisi =  st.Page("Pages/analisis.py", title="Análisis de rutinas")
pg = st.navigation([home, registro, consulta, analisi])
pg.run()

# ##### TODO: Agregar input para registrar el tiempo de sesión
# ##### TODO: Agregar visualización estadisticas
# ##### TODO: Mejorar la  interfaz general de la app
