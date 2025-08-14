import streamlit as st 
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pymongo import MongoClient
from bson.objectid import ObjectId

def main():

    """
        Categoría	Funciones principales
        Texto y marcado	st.write, st.markdown, st.title, st.header, st.subheader, st.text, st.latex, st.code, st.badge, st.caption, st.html 
        docs.streamlit.io
        +1

        Datos y tablas	st.dataframe, st.table, st.json, st.metric, st.data_editor 
        docs.streamlit.io
        +1

        Gráficos y multimedia	st.pyplot, st.line_chart, st.bar_chart, st.area_chart, st.altair_chart, st.plotly_chart, st.image, st.audio, st.video, st.map 
        docs.streamlit.io
        +1

        Widgets interactivos	st.button, st.checkbox, st.radio, st.selectbox, st.multiselect, st.slider, st.select_slider, st.text_input, st.text_area, st.number_input, st.date_input, st.time_input, st.file_uploader, st.color_picker, st.download_button 
        docs.streamlit.io
        +1

        Layouts y contenedores	st.sidebar, st.columns, st.tabs, st.expander, st.popover, st.container, st.empty, st.form 
        docs.streamlit.io
        +1

        Control de flujo	st.stop(), st.rerun(), st.switch_page(), st.navigation (multi-página) 
        docs.streamlit.io
        +2
        docs.streamlit.io
        +2

        Cache y estado	@st.cache_data, @st.cache_resource, st.session_state 
        docs.streamlit.io
        +1

        Estado y progreso	st.spinner, st.progress, st.status, st.toast, st.success, st.error, st.info, st.warning, st.exception, st.balloons, st.snow 
        docs.streamlit.io
        +1

        Navegación y chat	st.navigation, st.chat_input, st.chat_message
    """
    # st.title("Curso de streamlit")
    # st.header("Header")
    # st.subheader("Sub header")
    # st.write("Holi crayoli")

    # name = "Pedro"
    # st.text(f"Hola  {name}")
    # st.markdown("### Esto es un markdown")

    # st.success("ok 200")
    # st.warning("But 201")
    # st.info("Info 101")
    # st.error("Error 500")
    # st.exception("Upps algo pasó!! excepcion")

    # nombre = st.text_input("Escribe tu nombre")
    # edad = st.number_input("Edad", min_value=0, max_value=120)
    # opcion = st.selectbox("Elige una opción", ["A", "B", "C"])

    
    # if st.button("Saludar"):
    #     st.write(f"Hola {nombre}, tienes {edad} años y elegiste {opcion}")



  
    # df = pd.DataFrame({
    #     'Columna 1': [1, 2, 3],
    #     'Columna 2': ['A', 'B', 'C']
    # })

    # st.dataframe(df)



    # x = np.linspace(0, 10, 100)
    # y = np.sin(x)

    # fig, ax = plt.subplots()
    # ax.plot(x, y)
    # st.pyplot(fig)


    # archivo = st.file_uploader("Sube un CSV", type="csv")

    # if archivo:
    #     df = pd.read_csv(archivo)
    #     # st.dataframe(df)
    #     st.dataframe(df.head())

    #     # columna = st.selectbox("Selecciona una columna numérica", df.select_dtypes(float).columns)

    #     # fig, ax = plt.subplots()
    #     # ax.hist(df[columna], bins=20)
    #     # st.pyplot(fig)

    # choice = st.sidebar.radio("Elige una opción:", ["A", "B", "C"])
    # st.sidebar.write(f"Elegiste: {choice}")

    # # Configuración de página
    # st.set_page_config(page_title="Demo Sidebar", initial_sidebar_state="expanded")

    # # Barra lateral
    # with st.sidebar:
    #     st.title("Ajustes")
    #     name = st.text_input("Nombre")
    #     age = st.number_input("Edad", 0, 120, 25)
    #     graph_type = st.selectbox("Tipo de gráfica", ["line", "bar"])
    #     st.write("Hola,", name, "👋")

    #     # Contenido principal
    #     st.header("Gráfica de ejemplo")
    #     data = pd.DataFrame(np.random.randn(50, 3), columns=["a", "b", "c"])

    #     if graph_type == "line":
    #         st.line_chart(data)
    #     else:
    #         st.bar_chart(data)

    # ---------------------------
    # CONFIGURACIÓN DE MONGO
    # ---------------------------
#     MONGO_URI = "mongodb://localhost:27017/"  # Cambia si usas Atlas o diferente host
#     client = MongoClient(MONGO_URI)
#     db = client["mi_db"]          # Nombre de la base de datos
#     coleccion = db["usuarios"]    # Nombre de la colección

#     # ---------------------------
#     # CONFIGURACIÓN DE STREAMLIT
#     # ---------------------------
#     st.set_page_config(page_title="Dashboard MongoDB", layout="wide")

#     # ---------------------------
#     # MENÚ LATERAL
#     # ---------------------------
#     menu = st.sidebar.radio("Menú", ["Ver registros", "Agregar", "Actualizar", "Eliminar"])

#     # ---------------------------
#     # VER REGISTROS
#     # ---------------------------
#     # if menu == "Ver registros":
#     #     st.title("📋 Lista de Usuarios")
#     #     datos = list(coleccion.find())
#     #     if datos:
#     #         df = pd.DataFrame(datos)
#     #         st.dataframe(df)
#     #     else:
#     #         st.info("No hay registros en la base de datos.")

#     # # ---------------------------
#     # # AGREGAR REGISTRO
#     # # ---------------------------
#     # elif menu == "Agregar":
#     #     st.title("➕ Agregar Usuario")
#     #     nombre = st.text_input("Nombre")
#     #     edad = st.number_input("Edad", min_value=0, step=1)
#     #     email = st.text_input("Email")
#     #     pais = st.selectbox(
#     #         'Elige pais de residencia',
#     #         ['Mexico', 'EUA', "Canada"]
#     #     )

#     #     if st.button("Guardar"):
#     #         if nombre and email:
#     #             nuevo_usuario = {"nombre": nombre, "edad": edad, "email": email, "pais":pais}
#     #             coleccion.insert_one(nuevo_usuario)
#     #             st.success("Usuario agregado con éxito.")
#     #         else:
#     #             st.error("Nombre y email son obligatorios.")

#     # # ---------------------------
#     # # ACTUALIZAR REGISTRO
#     # # ---------------------------
#     # elif menu == "Actualizar":
#     #     st.title("✏️ Actualizar Usuario")
#     #     datos = list(coleccion.find())
#     #     if datos:
#     #         df = pd.DataFrame(datos)
#     #         usuario_id = st.selectbox("Selecciona usuario", df["_id"])
#     #         usuario_sel = coleccion.find_one({"_id": usuario_id})

#     #         nombre = st.text_input("Nombre", usuario_sel["nombre"])
#     #         edad = st.number_input("Edad", min_value=0, step=1, value=usuario_sel["edad"])
#     #         email = st.text_input("Email", usuario_sel["email"])
#     #         pais = st.selectbox("Pais", usuario_sel["pais"])

#     #         if st.button("Actualizar"):
#     #             coleccion.update_one(
#     #                 {"_id": usuario_id},
#     #                 {"$set": {"nombre": nombre, "edad": edad, "email": email, "pais":pais}}
#     #             )
#     #             st.success("Usuario actualizado con éxito.")
#     #     else:
#     #         st.warning("No hay registros para actualizar.")

#     # # ---------------------------
#     # # ELIMINAR REGISTRO
#     # # ---------------------------
#     # elif menu == "Eliminar":
#     #     st.title("🗑️ Eliminar Usuario")
#     #     datos = list(coleccion.find())
#     #     if datos:
#     #         df = pd.DataFrame(datos)
#     #         usuario_id = st.selectbox("Selecciona usuario a eliminar", df["_id"])
#     #         if st.button("Eliminar"):
#     #             coleccion.delete_one({"_id": usuario_id})
#     #             st.success("Usuario eliminado con éxito.")
#     #     else:
#     #         st.warning("No hay registros para eliminar.")

#     # ---------------------------
# # VER REGISTROS
# # ---------------------------
#     if menu.startswith("📋"):
#         tab1, tab2 = st.tabs(["📄 Lista completa", "🔍 Buscar usuario"])

#         with tab1:
#             df = cargar_datos()
#             if not df.empty:
#                 st.dataframe(df, use_container_width=True)
#             else:
#                 st.info("No hay registros en la base de datos.")

#         with tab2:
#             busqueda = st.text_input("Escribe un nombre, email o país para buscar")
#             if busqueda:
#                 resultados = list(coleccion.find({
#                     "$or": [
#                         {"nombre": {"$regex": busqueda, "$options": "i"}},
#                         {"email": {"$regex": busqueda, "$options": "i"}},
#                         {"pais": {"$regex": busqueda, "$options": "i"}}
#                     ]
#                 }))
#                 if resultados:
#                     st.dataframe(pd.DataFrame(resultados), use_container_width=True)
#                 else:
#                     st.warning("No se encontraron resultados.")

#     # ---------------------------
#     # AGREGAR REGISTRO
#     # ---------------------------
#     elif menu.startswith("➕"):
#         st.subheader("Agregar nuevo usuario")
#         col1, col2 = st.columns(2)

#         with col1:
#             nombre = st.text_input("Nombre")
#             edad = st.number_input("Edad", min_value=0, step=1)
#         with col2:
#             email = st.text_input("Email")
#             pais = st.selectbox(
#                 'Elige país de residencia',
#                 ['Mexico', 'EUA', 'Canada']
#             )

#         if st.button("💾 Guardar usuario", type="primary"):
#             if nombre and email:
#                 coleccion.insert_one({
#                     "nombre": nombre,
#                     "edad": edad,
#                     "email": email,
#                     "pais": pais
#                 })
#                 st.success(f"Usuario **{nombre}** agregado con éxito ✅")
#             else:
#                 st.error("El nombre y el email son obligatorios.")

#     # ---------------------------
#     # ACTUALIZAR REGISTRO
#     # ---------------------------
#     elif menu.startswith("✏️"):
#         st.subheader("Actualizar usuario existente")
#         df = cargar_datos()

#         if not df.empty:
#             usuario_id = st.selectbox("Selecciona usuario", df["_id"])
#             usuario_sel = coleccion.find_one({"_id": ObjectId(usuario_id)})

#             col1, col2 = st.columns(2)
#             with col1:
#                 nombre = st.text_input("Nombre", usuario_sel.get("nombre", ""))
#                 edad = st.number_input("Edad", min_value=0, step=1, value=usuario_sel.get("edad", 0))
#             with col2:
#                 email = st.text_input("Email", usuario_sel.get("email", ""))
#                 pais = st.selectbox(
#                     'Elige país de residencia',
#                     ['Mexico', 'EUA', 'Canada'],
#                     index=['Mexico', 'EUA', 'Canada'].index(usuario_sel.get("pais", "Mexico"))
#                 )

#             if st.button("✏️ Actualizar", type="primary"):
#                 coleccion.update_one(
#                     {"_id": ObjectId(usuario_id)},
#                     {"$set": {"nombre": nombre, "edad": edad, "email": email, "pais": pais}}
#                 )
#                 st.success("Usuario actualizado con éxito ✅")
#         else:
#             st.warning("No hay registros para actualizar.")

#     # ---------------------------
#     # ELIMINAR REGISTRO
#     # ---------------------------
#     elif menu.startswith("🗑️"):
#         st.subheader("Eliminar usuario")
#         df = cargar_datos()

#         if not df.empty:
#             usuario_id = st.selectbox("Selecciona usuario a eliminar", df["_id"])
#             usuario_sel = coleccion.find_one({"_id": ObjectId(usuario_id)})

#             st.write(f"**Nombre:** {usuario_sel.get('nombre', '')}")
#             st.write(f"**Email:** {usuario_sel.get('email', '')}")
#             st.write(f"**País:** {usuario_sel.get('pais', '')}")

#             if st.button("❌ Eliminar usuario", type="primary"):
#                 coleccion.delete_one({"_id": ObjectId(usuario_id)})
#                 st.success("Usuario eliminado con éxito ✅")
#         else:
#             st.warning("No hay registros para eliminar.")


# ---------------------------
# CONFIGURACIÓN DE MONGO
# ---------------------------
    MONGO_URI = "mongodb://localhost:27017/"  # Cambia si usas Atlas
    client = MongoClient(MONGO_URI)
    db = client["mi_db"]
    coleccion = db["usuarios"]

    # ---------------------------
    # CONFIGURACIÓN STREAMLIT
    # ---------------------------
    st.set_page_config(
        page_title="Dashboard MongoDB",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.title("📊 Dashboard MongoDB con País")
    st.markdown("Administra la colección **usuarios** con campo de país incluido.")

    # ---------------------------
    # FUNCIÓN PARA CARGAR DATOS
    # ---------------------------
    def cargar_datos():
        datos = list(coleccion.find())
        if datos:
            return pd.DataFrame(datos)
        return pd.DataFrame(columns=["_id", "nombre", "edad", "email", "pais"])

    # ---------------------------
    # MENÚ LATERAL
    # ---------------------------
    menu = st.sidebar.radio(
        "📌 Menú",
        ["📋 Ver registros", "➕ Agregar", "✏️ Actualizar", "🗑️ Eliminar"]
    )

    # ---------------------------
    # VER REGISTROS
    # ---------------------------
    if menu.startswith("📋"):
        tab1, tab2 = st.tabs(["📄 Lista completa", "🔍 Buscar usuario"])

        with tab1:
            df = cargar_datos()
            if not df.empty:
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No hay registros en la base de datos.")

        with tab2:
            busqueda = st.text_input("Escribe un nombre, email o país para buscar")
            if busqueda:
                resultados = list(coleccion.find({
                    "$or": [
                        {"nombre": {"$regex": busqueda, "$options": "i"}},
                        {"email": {"$regex": busqueda, "$options": "i"}},
                        {"pais": {"$regex": busqueda, "$options": "i"}}
                    ]
                }))
                if resultados:
                    st.dataframe(pd.DataFrame(resultados), use_container_width=True)
                else:
                    st.warning("No se encontraron resultados.")

    # ---------------------------
    # AGREGAR REGISTRO
    # ---------------------------
    elif menu.startswith("➕"):
        st.subheader("Agregar nuevo usuario")
        col1, col2 = st.columns(2)

        with col1:
            nombre = st.text_input("Nombre")
            edad = st.number_input("Edad", min_value=0, step=1)
        with col2:
            email = st.text_input("Email")
            pais = st.selectbox(
                'Elige país de residencia',
                ['Mexico', 'EUA', 'Canada']
            )

        if st.button("💾 Guardar usuario", type="primary"):
            if nombre and email:
                coleccion.insert_one({
                    "nombre": nombre,
                    "edad": edad,
                    "email": email,
                    "pais": pais
                })
                st.success(f"Usuario **{nombre}** agregado con éxito ✅")
            else:
                st.error("El nombre y el email son obligatorios.")

    # ---------------------------
    # ACTUALIZAR REGISTRO
    # ---------------------------
    elif menu.startswith("✏️"):
        st.subheader("Actualizar usuario existente")
        df = cargar_datos()

        if not df.empty:
            usuario_id = st.selectbox("Selecciona usuario", df["_id"])
            usuario_sel = coleccion.find_one({"_id": ObjectId(usuario_id)})

            col1, col2 = st.columns(2)
            with col1:
                nombre = st.text_input("Nombre", usuario_sel.get("nombre", ""))
                edad = st.number_input("Edad", min_value=0, step=1, value=usuario_sel.get("edad", 0))
            with col2:
                email = st.text_input("Email", usuario_sel.get("email", ""))
                pais = st.selectbox(
                    'Elige país de residencia',
                    ['Mexico', 'EUA', 'Canada'],
                    index=['Mexico', 'EUA', 'Canada'].index(usuario_sel.get("pais", "Mexico"))
                )

            if st.button("✏️ Actualizar", type="primary"):
                coleccion.update_one(
                    {"_id": ObjectId(usuario_id)},
                    {"$set": {"nombre": nombre, "edad": edad, "email": email, "pais": pais}}
                )
                st.success("Usuario actualizado con éxito ✅")
        else:
            st.warning("No hay registros para actualizar.")

    # ---------------------------
    # ELIMINAR REGISTRO
    # ---------------------------
    elif menu.startswith("🗑️"):
        st.subheader("Eliminar usuario")
        df = cargar_datos()

        if not df.empty:
            usuario_id = st.selectbox("Selecciona usuario a eliminar", df["_id"])
            usuario_sel = coleccion.find_one({"_id": ObjectId(usuario_id)})

            st.write(f"**Nombre:** {usuario_sel.get('nombre', '')}")
            st.write(f"**Email:** {usuario_sel.get('email', '')}")
            st.write(f"**País:** {usuario_sel.get('pais', '')}")

            if st.button("❌ Eliminar usuario", type="primary"):
                coleccion.delete_one({"_id": ObjectId(usuario_id)})
                st.success("Usuario eliminado con éxito ✅")
        else:
            st.warning("No hay registros para eliminar.")







if __name__ == '__main__':
    main()