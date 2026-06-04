# Importa la librería para conectarse a MySQL
import pymysql

def recupera_categoria():

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nombre
        FROM categorias
        ORDER BY nombre
    """)
    categorias = cursor.fetchall()

    conn.close()

    return categorias


def recupera_preguntas(cat):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )

    cursor = conn.cursor()

    consulta = """
        SELECT
            p.id,
            p.pregunta,
            p.opcion_a,
            p.opcion_b,
            p.opcion_c,
            p.opcion_d,
            p.respuesta_correcta
        FROM preguntas p
        INNER JOIN categorias c
            ON p.categoria_id = c.id
        WHERE c.nombre = %s
    """

    cursor.execute(consulta, (cat,))

    registros = cursor.fetchall()

    preguntas = []

    for r in registros:

        correcta = r[6]

        if correcta == "A":
            correcta = 1
        elif correcta == "B":
            correcta = 2
        elif correcta == "C":
            correcta = 3
        elif correcta == "D":
            correcta = 4

        preguntas.append(
            (
                r[0],  # id pregunta
                r[1],  # pregunta
                r[2],  # opcion A
                r[3],  # opcion B
                r[4],  # opcion C
                r[5],  # opcion D
                correcta
            )
        )

    conn.close()

    return preguntas


def recupera_usuarios():

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT nombre
        FROM usuario
        ORDER BY nombre
    """)

    usuarios = cursor.fetchall()

    conn.close()

    return usuarios


def actualizar_puntos(id_usuario, id_categoria, puntos):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute(
        "CALL sp_actualiza_usuario_categoria(%s,%s,%s)",
        (id_usuario, id_categoria, puntos)
    )

    conn.commit()

    conn.close()


def obtener_puntos(id_usuario):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(puntos)
        FROM usuario_categoria
        WHERE id_usuario = %s
    """, (id_usuario,))

    resultado = cursor.fetchone()

    conn.close()

    if resultado[0] is None:
        return 0

    return resultado[0]


def obtener_id_usuario(nombre):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id_usuario
        FROM usuario
        WHERE nombre = %s
        """,
        (nombre,)
    )

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        return resultado[0]

    return None