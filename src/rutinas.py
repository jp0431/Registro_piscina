from src.utilities import *
PISCINA = 25
rutina_A = {"Rutina Tren Superior": {
    "Braza suave": 4, "Crol": 12, "Espalda": 6, "Crol ritmo moderado": 4, "Braza suave": 2}
}
rutina_B = {"Rutina Tren Inferior": {
    "Crol suave": 4, "Piernas con tabla": 6, "Braza": 6, "Espalda con tablas": 4, "Crol ritmo moderado": 2, "Braza suave": 2}
}
rutina_C = {"Rutina Cuerpo Completo": {
    "Braza suave": 4, "Crol": 8, "Espalda": 6, "Piernas con tabla": 4, "Crol ritmo moderado": 4, "Braza suave": 2}
}
tecnicas = ["Braza suave", "Crol", "Espalda", "Crol ritmo moderado", "Piernas con tabla"]
dict_rutinas = {"Rutina Tren Superior": rutina_A, "Rutina Tren Inferior": rutina_B, "Rutina Cuerpo Completo": rutina_C}
def calculo_rutina():
    rutinas = [rutina_A, rutina_B, rutina_C]
    for rutina in rutinas:
        piscinas =0
        for nombre, tecnicas in rutina.items():
                for  repeticiones in tecnicas.items():
                    piscinas += repeticiones[1]
                print(f"Total de piscinas para la rutina de {nombre} es: {piscinas}")
def obtener_tecnicas():
    return tecnicas
def st_agregar_tecnica():
    st.session_state.num_tecnicas_extra += 1
def obtener_rutinas():
    rutinas = ["", list(rutina_A.keys())[0], list(rutina_B.keys())[0], list(rutina_C.keys())[0]]
    return rutinas

def mostrar_rutina(rutina, registrar=False):
    rutina = dict_rutinas[rutina]
    tecnicas_registradas = []
    repeticiones_registradas = []
    piscinas_registradas = 0
    for nombre, tecnicas in rutina.items():
        for tecnica, repeticiones in tecnicas.items():
            if registrar:
                tecnicas_registradas.append(tecnica)
                repeticiones_registradas.append(repeticiones)
            else:          
                st.write(f"{tecnica}: {repeticiones} piscinas")
                piscinas_registradas += repeticiones
    st.write(f"Total de piscinas realizadas: {piscinas_registradas}")
    st.write(f"Total de metros realizados: {piscinas_registradas * PISCINA} metros")           
    if rutina and registrar:
        return tecnicas_registradas, repeticiones_registradas
    else: return None, None      
    

def registrar_rutina(rutina, fecha, tecnicas, repeticiones, metros):
    resultado = []
    archivo = pathlib.Path("Data/registro_rutinas.csv")
    for tecnica in zip(tecnicas, repeticiones, metros):
        resultado.append({"Fecha": fecha, "Rutina": rutina, "Técnica": tecnica[0], "Repeticiones": tecnica[1], "Metros": tecnica[2]})
    df_rutirna = pd.DataFrame(resultado)
    df_rutirna.to_csv("Data/registro_rutinas.csv", index=False, sep =';', mode='a', header=not archivo.exists() or archivo.stat().st_size == 0)
    for key in list(st.session_state.keys()):
        if key.startswith(("rutina_", "tecnica_extra_", "repe_extra_")):
            del st.session_state[key]

# Reiniciar las técnicas adicionales
    st.session_state.tecnicas_extra = []
    st.session_state.contador_tecnicas = 0

    # Mostrar confirmación
    st.session_state.seleccion_registro = None
    st.session_state.rutina_registrada = True


#print(mostrar_rutina("Rutina Tren Superior"))