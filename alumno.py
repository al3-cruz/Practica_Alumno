CAMPOS = ["codigo", "nombre", "edad", "genero", "carrera", "semestre", "email", "activo", "establecimiento"]  

def datos_demo():
    """Devuelve lista inicial (simple). Puedes ajustarla si quieres."""
    return [
        {"codigo": "A001", "nombre": "Ana Perez",   "edad": 18, "genero": "M", "carrera": "SIS", "semestre": 1, "email": "ana@ucb.bo",  "activo": True, "establecimiento": "UCB"},
        {"codigo": "A002", "nombre": "Luis Rivera", "edad": 18, "genero": "H", "carrera": "SIS", "semestre": 2, "email": "luis@ucb.bo", "activo": True, "establecimiento": "UCB"},
        {"codigo": "A003", "nombre": "Carla Gomez", "edad": 18, "genero": "M", "carrera": "ADM", "semestre": 3, "email": "carla@ucb.bo","activo": True, "establecimiento": "UCB"},
    ]

def buscar_por_codigo(data, codigo):
    for i, a in enumerate(data):
        if a.get("codigo") == codigo:
            return i
    return -1

# ----- Helpers -----
def _leer_no_vacio(prompt):
    while True:
        v = input(prompt).strip()
        if v:
            return v
        print("  * No puede estar vacío.")

def _leer_entero_min(prompt, minimo=1):
    while True:
        txt = input(prompt).strip()
        try:
            n = int(txt)
            if n >= minimo:
                return n
            print(f"  * Debe ser >= {minimo}.")
        except ValueError:
            print("  * Debe ser un número entero.")

def _leer_email(prompt):
    while True:
        e = input(prompt).strip()
        if "@" in e:
            return e
        print("  * Email inválido (debe contener '@').")

def _leer_activo_bool(prompt, default=True):
    while True:
        txt = input(f"{prompt} [{'s' if default else 'n'}]: ").strip().lower()
        if txt == "":
            return default
        if txt in ("s", "si", "y", "yes", "true", "t", "1"):
            return True
        if txt in ("n", "no", "false", "f", "0"):
            return False
        print("  * Responde 's' o 'n' (o Enter para dejar por defecto).")

def _leer_genero(prompt):
    while True:
        g = input(prompt).strip().upper()
        if g in ("H", "M"):
            return g
        print("  * Género inválido. Usa 'H' o 'M'.")

# ====== Operaciones CRUD ======
def registrar(data):
    print("\n> Registrar alumno:")
    codigo = _leer_no_vacio("Código del nuevo estudiante: ").upper()
    if buscar_por_codigo(data, codigo) != -1:
        print("  * Código existente, ingresa otro.")
        return

    nombre = _leer_no_vacio("Nombre: ")
    edad = _leer_entero_min("Edad: ", minimo=1)
    genero = _leer_genero("Género (H o M): ")
    carrera = _leer_no_vacio("Carrera: ")
    semestre = _leer_entero_min("Semestre: ", minimo=1)
    email = _leer_email("Email: ")
    activo = _leer_activo_bool("¿Activo? (S/N): ")
    establecimiento = _leer_no_vacio("Establecimiento: ")

    nuevo = {
        "codigo": codigo,
        "nombre": nombre,
        "edad": edad,
        "genero": genero,
        "carrera": carrera,
        "semestre": semestre,
        "email": email,
        "activo": activo,
        "establecimiento": establecimiento,
    }
    data.append(nuevo)
    print(" Alumno registrado con éxito.")

def buscar(data):
    print("\n> Buscar alumno")
    codigo = input("Ingrese el código del estudiante: ").strip().upper()
    buscado = buscar_por_codigo(data, codigo)
    if buscado == -1:
        print("  * Alumno no encontrado.")
        return
    print("Alumno encontrado:")
    alumno = data[buscado]
    for campo in CAMPOS:
        print(f"  {campo}: {alumno[campo]}")

def actualizar(data):
    print("\n> Actualizar alumno")
    codigo = input("Ingrese el código del estudiante que desea actualizar: ").strip().upper()
    buscado = buscar_por_codigo(data, codigo)
    if buscado == -1:
        print("  * Alumno no encontrado.")
        return

    print("Alumno encontrado.")
    alumno = data[buscado]
    print("(Enter = mantener):")

    nombre = input(f"Nombre [{alumno['nombre']}]: ").strip() or alumno["nombre"]

    nueva_edad = input(f"Edad [{alumno['edad']}]: ").strip()
    if nueva_edad:
        try:
            edad = int(nueva_edad)
            if edad < 1:
                print("  * Edad inválida.")
                return
        except ValueError:
            print("  * Edad debe ser un número.")
            return
    else:
        edad = alumno["edad"]

    genero = input(f"Género [{alumno['genero']}]: ").strip().upper() or alumno["genero"]
    carrera = input(f"Carrera [{alumno['carrera']}]: ").strip() or alumno["carrera"]

    nuevo_sem = input(f"Semestre [{alumno['semestre']}]: ").strip()
    if nuevo_sem:
        try:
            semestre = int(nuevo_sem)
            if semestre < 1:
                print("  * Semestre inválido.")
                return
        except ValueError:
            print("  * Semestre debe ser un número.")
            return
    else:
        semestre = alumno["semestre"]

    email = input(f"Email [{alumno['email']}]: ").strip() or alumno["email"]
    if "@" not in email:
        print("  * Email inválido.")
        return

    establecimiento = input(f"Establecimiento [{alumno['establecimiento']}]: ").strip() or alumno["establecimiento"]
    activo = _leer_activo_bool("¿Activo?", default=alumno['activo'])

    alumno.update({
        "nombre": nombre,
        "edad": edad,
        "genero": genero,
        "carrera": carrera,
        "semestre": semestre,
        "email": email,
        "establecimiento": establecimiento,
        "activo": activo
    })

    print(" Alumno actualizado con éxito.")

def dar_de_baja(data):
    print("\n> Dar de baja")
    codigo = input("Código: ").strip().upper()
    buscado = buscar_por_codigo(data, codigo)
    if buscado == -1:
        print("  * Alumno no encontrado.")
        return
    data[buscado]["activo"] = False
    print(" Alumno dado de baja correctamente.")

def listar(data):
    print("\n> Listado de alumnos")
    if not data:
        print("  No hay alumnos registrados.")
        return
    for alumno in data:
        estado = "Activo" if alumno["activo"] else "Inactivo"
        print(f"- {alumno['codigo']}: {alumno['nombre']} | Edad: {alumno['edad']} | Género: {alumno['genero']} | "
                f"Carrera: {alumno['carrera']} | Sem: {alumno['semestre']} | "
                f"Email: {alumno['email']} | Establecimiento: {alumno['establecimiento']} | Estado: {estado}")
