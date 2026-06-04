import random   
from tkinter import *  
from tkinter import ttk 
from tkinter import messagebox  
from Conecta_bd import *  

pantalla = Tk()
pantalla.resizable(1, 1)
pantalla.geometry("1400x800") 
pantalla.config(background="#1C1C1C")  
pantalla.title("Ignorancia-BD")  

fon = PhotoImage(file=r"./imagenes/pista.png")
fond = Label(pantalla, image=fon, bg="#1C1C1C", width=1400, height=610).place(x=0, y=200)

seleccion = ()

str_preg = StringVar()
str_res1 = StringVar()
str_res2 = StringVar()
str_res3 = StringVar()
str_res4 = StringVar()
str_sig = StringVar()

correcto = 0  

x1 = 10  
x2 = 10  
x3 = 10  
x4 = 10  
turno = 1  

def verificar_ganador():
    global x1, x2, x3, x4

    nom1 = jugador1.get()
    nom2 = jugador2.get()
    nom3 = jugador3.get()

    id1 = obtener_id_usuario(nom1)
    id2 = obtener_id_usuario(nom2)
    id3 = obtener_id_usuario(nom3)

    if x4 >= 1150:
      mensaje = "La Ignorancia llegó primero a la meta.\n\n"
      mensaje += "Sigan estudiando para la próxima partida.\n\n"

    elif x1 >= 1150 or x2 >= 1150 or x3 >= 1150:

        posiciones = [
            (x1, nom1, id1),
            (x2, nom2, id2),
            (x3, nom3, id3)
        ]
        posiciones.sort(reverse=True)

        puntos = [3, 2, 1]

        mensaje = f"¡Felicidades {posiciones[0][1]}!\n\n"
        mensaje += "Has llegado primero a la meta.\n\n"
        mensaje += "Puntos obtenidos en esta partida:\n"

        for i in range(3):
            nombre = posiciones[i][1]
            id_u = posiciones[i][2]
            pts = puntos[i]

            mensaje += f"{nombre}: {pts} pts\n"
            actualizar_puntos(id_u, 1, pts)
    else:
        return  
    total1 = obtener_puntos(id1)
    total2 = obtener_puntos(id2)
    total3 = obtener_puntos(id3)

    mensaje += "\nPuntos acumulados:\n"
    mensaje += f"{nom1}: {total1} pts\n"
    mensaje += f"{nom2}: {total2} pts\n"
    mensaje += f"{nom3}: {total3} pts\n"
    respuesta = messagebox.askquestion(
        "Fin del juego",
        mensaje + "\n¿Quieres volver a jugar?"
    )
    if respuesta == "yes":
        reiniciar_juego()
    else:
        pantalla.destroy()

def reiniciar_juego():
    global x1, x2, x3, x4, turno
    x1 = x2 = x3 = x4 = 10
    turno = 1
    j1.place(x=x1, y=280)
    j2.place(x=x2, y=400)
    j3.place(x=x3, y=510)
    bu.place(x=x4, y=640)
    str_sig.set("Jugador 1")
    sel_preg()

def avanza_jug():
    global x1, x2, x3
    if turno == 1 and x1 < 1150:
        x1 += 100
        j1.place(x=x1, y=280)
    elif turno == 2 and x2 < 1150:
        x2 += 100
        j2.place(x=x2, y=400)
    elif turno == 3 and x3 < 1150:
        x3 += 100
        j3.place(x=x3, y=510)

def opc1():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 1:
        avanza_jug()
    else:
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1
    str_sig.set("Jugador " + str(turno))
    verificar_ganador()


def opc2():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 2:
        avanza_jug()
    else:
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1
    str_sig.set("Jugador " + str(turno))
    verificar_ganador()


def opc3():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 3:
        avanza_jug()
    else:
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1
    str_sig.set("Jugador " + str(turno))
    verificar_ganador()


def opc4():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 4:
        avanza_jug()
    else:
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1
    str_sig.set("Jugador " + str(turno))
    verificar_ganador()

def sel_preg():
    global str_preg, correcto
    tam = len(seleccion)
    if tam != 0:
        n = random.randint(0, tam - 1)
        str_preg.set(seleccion[n][1])
        str_res1.set(seleccion[n][2])
        str_res2.set(seleccion[n][3])
        str_res3.set(seleccion[n][4])
        str_res4.set(seleccion[n][5])
        correcto = seleccion[n][6]
        r1.config(state=NORMAL)
        r2.config(state=NORMAL)
        r3.config(state=NORMAL)
        r4.config(state=NORMAL)
    else:
        str_preg.set("categoria sin preguntas")
        str_res1.set("")
        str_res2.set("")
        str_res3.set("")
        str_res4.set("")
        r1.config(state=DISABLED)
        r2.config(state=DISABLED)
        r3.config(state=DISABLED)
        r4.config(state=DISABLED)

def preguntas(event):
    global seleccion
    jugador1.config(state="readonly")
    jugador2.config(state="readonly")
    jugador3.config(state="readonly")
    cat = event.widget.get()
    seleccion = recupera_preguntas(cat)
    sel_preg()

def pregunta_sig():
    global seleccion
    cat = categorias.get()
    seleccion = recupera_preguntas(cat)
    sel_preg()

cats = recupera_categoria()
usuarios = recupera_usuarios()

pantalla.option_add("*TCombobox*Listbox.font", ("Helvetica", 16))

eti = Label(pantalla, text="Categorias", font="Helvetica 18 bold", bg="#111111", fg="white")
eti.place(x=10, y=30)

categorias = ttk.Combobox(pantalla, font="Helvetica 18 bold", state="readonly")
categorias["values"] = cats
categorias.place(x=150, y=30)
categorias.bind("<<ComboboxSelected>>", preguntas)

sig = Button(pantalla, text="Siguiente", command=pregunta_sig, font="Helvetica 14 bold", bg="#004AAD")
sig.place(x=950, y=30)

str_sig.set("Jugador 1")
sig_jug = Label(pantalla, textvariable=str_sig,font="Helvetica 18 bold", bg="#111111", fg="white")

sig_jug.place(x=750, y=30)

lista_usuarios = [u[0] for u in usuarios]

lab_j1 = Label(pantalla,text="Jugador 1", font="Helvetica 12 bold", bg="#111111", fg="white")
lab_j1.place(x=1100, y=30)

lab_j2 = Label(pantalla,text="Jugador 2", font="Helvetica 12 bold", bg="#111111", fg="white")
lab_j2.place(x=1100, y=60)

lab_j3 = Label(pantalla,text="Jugador 3", font="Helvetica 12 bold", bg="#111111", fg="white")
lab_j3.place(x=1100, y=90)

jugador1 = ttk.Combobox(pantalla, values=lista_usuarios, state="readonly", width=15)
jugador1.place(x=1220, y=30)

jugador2 = ttk.Combobox(pantalla, values=lista_usuarios, state="readonly", width=15)
jugador2.place(x=1220, y=60)

jugador3 = ttk.Combobox(pantalla, values=lista_usuarios, state="readonly", width=15)
jugador3.place(x=1220, y=90)
 
eti = Label(pantalla, text="Pregunta",font="Helvetica 18 bold", bg="#111111", fg="white")
eti.place(x=10, y=80)

pre = Entry(pantalla, textvariable=str_preg, font="Helvetica 18 bold", bg="#EAEAEA", width=55, state=DISABLED)
pre.place(x=150, y=80)

r1 = Button(pantalla, textvariable=str_res1, command=opc1, font="Helvetica 14 bold", bg="#2F2F2F", fg="white", width=25)
r1.place(x=50, y=160)

r2 = Button(pantalla, textvariable=str_res2, command=opc2, font="Helvetica 14 bold", bg="#2F2F2F", fg="white", width=25)
r2.place(x=370, y=160)

r3 = Button(pantalla, textvariable=str_res3, command=opc3, font="Helvetica 14 bold", bg="#2F2F2F", fg="white", width=25)
r3.place(x=690, y=160)

r4 = Button(pantalla, textvariable=str_res4, command=opc4, font="Helvetica 14 bold", bg="#2F2F2F", fg="white", width=25)
r4.place(x=1010, y=160)

ju1 = PhotoImage(file=r"./imagenes/perro1.png")
j1 = Label(pantalla, image=ju1, bg="gray5")
j1 = Label(pantalla, image=ju1, bg="gray5", borderwidth=0, highlightthickness=0)
j1.place(x=10, y=280)

ju2 = PhotoImage(file=r"./imagenes/perro2.png")
j2 = Label(pantalla, image=ju2, bg="gray5")
j2.place(x=10, y=400)

ju3 = PhotoImage(file=r"./imagenes/perro3.png")
j3 = Label(pantalla, image=ju3, bg="gray5")
j3.place(x=10, y=510)

bur = PhotoImage(file=r"./imagenes/perro4.png")
bu = Label(pantalla, image=bur, bg="gray5")
bu.place(x=10, y=630)

pantalla.mainloop()
