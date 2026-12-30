from utilities import st, datetime
from rutinas import obtener_rutinas, mostrar_rutina, registrar_rutina, st_agregar_tecnica, obtener_tecnicas
rutinas = obtener_rutinas()
home = st.Page("Pages/info_ruti.py", title="Información de rutinas")
registro = st.Page("Pages/regis_ruti.py", title="Registro de rutinas")
consulta = st.Page("Pages/consulta.py", title="Consulta de rutinas")
pg = st.navigation([home, registro, consulta])
pg.run()
# st.title("App gestión rutinas de natación")
# st.write("Aplicación para gestionar rutinas de natación de la semana")
# if st.session_state.pop("rutina_registrada", False):
#     st.success("Rutina registrada correctamente")

# if "tecnicas_extra" not in st.session_state:
#     st.session_state.tecnicas_extra = []

# if "contador_tecnicas" not in st.session_state:
#     st.session_state.contador_tecnicas = 0


    
# def st_agregar_tecnica():
#     st.session_state.tecnicas_extra.append(
#         st.session_state.contador_tecnicas
#     )
#     st.session_state.contador_tecnicas += 1

# seleccion = st.selectbox(
#     "Elige una rutina",
#     rutinas,
#     index=0,
#     placeholder="Selecciona una rutina...",


# )
# if seleccion:
# #     mostrar_rutina(seleccion)
    
# st.write("REGISTRAR RUTINA")
# fecha = st.date_input("Selecciona la fecha", datetime.date.today())

# rutina_actual = st.selectbox(
#     "Selecciona la rutina que has realizado",
#     rutinas,
#     key="seleccion_registro"

# )
# def st_eliminar_tecnica(i):
#     st.session_state.tecnicas_extra.remove(i)
# if rutina_actual:
#     tecnicas, repeticiones = mostrar_rutina(rutina_actual, registrar=True)
#     st.write(f"Has realizado la rutina {rutina_actual} el día {fecha}")
#     st.write("Técnicas realizadas:")
#     total_rep = 0
#     tecnicas_reg = []
#     for tecnica, repeticiones in zip(tecnicas, repeticiones):
#         st.write(f"{tecnica}")
#         repe = st.number_input(f"Introduce el número de piscinas realizadas para {tecnica}", min_value=0, value=repeticiones)
#         total_rep += repe
#         tecnicas_reg.append((tecnica, repe))
        
        
#     # Técnicas adicionales
#     for i in st.session_state.tecnicas_extra:

#         col1, col2, col3 = st.columns(
#             [3, 1, 0.5],
#             vertical_alignment="bottom"
#         )

#         with col1:
#             tecnica_extra = st.selectbox(
#                 "Selecciona la técnica",
#                 obtener_tecnicas(),
#                 key=f"tecnica_extra_{i}"
#             )

#         with col2:
#             repe_extra = st.number_input(
#                 "Piscinas",
#                 min_value=0,
#                 value=0,
#                 key=f"repe_extra_{i}"
#             )

#         with col3:
#             st.button(
#                 "🗑️",
#                 key=f"eliminar_extra_{i}",
#                 on_click=st_eliminar_tecnica,
#                 args=(i,),
#                 help="Eliminar técnica"
#             )

#         total_rep += repe_extra
#         tecnicas_reg.append((tecnica_extra, repe_extra))
# ##### TODO: Agregar input para registrar el tiempo de sesión
# ##### TODO: Agregar opción consulta dias anteriores y mostrar rutinas realizadas
# ##### TODO: Agregar visualización estadisticas
# ##### TODO: Separar proyecto en diferentes paginas de streamlit
#     st.button("Agregar técnica", on_click=st_agregar_tecnica)
#     st.write(f"Total de piscinas realizadas: {total_rep}")
#     st.write(f"Metros totales realizados: {total_rep * 25} metros")
#     st.button("Registrar rutina", on_click=registrar_rutina, args=(rutina_actual, fecha, [t[0] for t in tecnicas_reg], [t[1] for t in tecnicas_reg], [t[1]*25  for t in tecnicas_reg])  )
