from database import get_connection, create_tables
from auth import hash_password


def seed():
    create_tables()
    conn = get_connection()
    c = conn.cursor()

    existing = c.execute("SELECT COUNT(*) FROM muscle_groups").fetchone()[0]
    if existing > 0:
        print("Base de datos ya tiene datos, se omite seed.")
        conn.close()
        return

    # -- Usuario admin --
    c.execute(
        "INSERT INTO users (username, hashed_password) VALUES (?, ?)",
        ("admin", hash_password("admin123")),
    )

    # -- Grupos musculares --
    muscle_groups = [
        (1, "Pecho", "Músculos pectorales mayores y menores"),
        (2, "Espalda", "Dorsales, trapecios, romboides y erectores espinales"),
        (3, "Piernas", "Cuádriceps, femorales y aductores"),
        (4, "Hombros", "Deltoides anterior, lateral y posterior"),
        (5, "Bíceps", "Bíceps braquial y braquial anterior"),
        (6, "Tríceps", "Tríceps braquial"),
        (7, "Abdomen", "Recto abdominal, oblicuos y transverso"),
        (8, "Glúteos", "Glúteo mayor, medio y menor"),
    ]
    c.executemany(
        "INSERT INTO muscle_groups (id, name, description) VALUES (?, ?, ?)",
        muscle_groups,
    )

    # -- Metas / objetivos --
    goals = [
        (1, "Quema de grasa", "Rutinas de alta intensidad para maximizar el gasto calórico y la quema de grasa corporal"),
        (2, "Aumento de músculo", "Rutinas de hipertrofia con volumen moderado-alto para ganar masa muscular"),
        (3, "Recomposición corporal", "Rutinas equilibradas que combinan fuerza y definición para mejorar la composición corporal"),
    ]
    c.executemany(
        "INSERT INTO goals (id, name, description) VALUES (?, ?, ?)", goals
    )

    # -- Ejercicios (30+) --
    exercises = [
        # Pecho (1)
        (1, "Press de banca con barra", "Ejercicio compuesto para pectorales, hombros y tríceps", 1, "intermedio", "Barra, banco plano", "1. Acuéstate en el banco con los pies firmes en el suelo. 2. Sujeta la barra con agarre ligeramente superior al ancho de hombros. 3. Baja la barra hasta el pecho controlando el movimiento. 4. Empuja hacia arriba hasta extender los brazos."),
        (2, "Press inclinado con mancuernas", "Enfocado en la parte superior del pectoral", 1, "intermedio", "Mancuernas, banco inclinado", "1. Siéntate en un banco inclinado a 45°. 2. Sujeta una mancuerna en cada mano a la altura de los hombros. 3. Empuja hacia arriba hasta extender los brazos. 4. Baja lentamente."),
        (3, "Aperturas con mancuernas", "Aislamiento del pectoral con movimiento de abrazo", 1, "principiante", "Mancuernas, banco plano", "1. Acuéstate en banco plano con mancuernas sobre el pecho. 2. Abre los brazos en arco hacia los lados. 3. Vuelve a la posición inicial contrayendo el pecho."),
        (4, "Flexiones de pecho", "Ejercicio clásico de peso corporal", 1, "principiante", "ninguno", "1. Colócate en posición de plancha con manos separadas al ancho de hombros. 2. Baja el pecho hacia el suelo. 3. Empuja hacia arriba."),
        (5, "Press declinado con barra", "Enfocado en la parte inferior del pectoral", 1, "intermedio", "Barra, banco declinado", "1. Acuéstate en banco declinado y sujeta la barra. 2. Baja controladamente hasta el pecho inferior. 3. Presiona hacia arriba."),

        # Espalda (2)
        (6, "Dominadas (pull-ups)", "Ejercicio compuesto de espalda y bíceps", 2, "avanzado", "Barra de dominadas", "1. Sujeta la barra con agarre prono, manos separadas al ancho de hombros. 2. Tira del cuerpo hacia arriba hasta que la barbilla pase la barra. 3. Baja controladamente."),
        (7, "Remo con barra", "Ejercicio compuesto para dorsales y trapecios", 2, "intermedio", "Barra", "1. Pies separados al ancho de hombros, inclina el torso a 45°. 2. Sujeta la barra con agarre prono. 3. Lleva la barra hacia el abdomen contrayendo la espalda."),
        (8, "Jalón al pecho (lat pulldown)", "Alternativa a dominadas para dorsales", 2, "principiante", "Máquina de polea alta", "1. Siéntate en la máquina con las rodillas sujetas. 2. Sujeta la barra ancha. 3. Tira de la barra hacia el pecho."),
        (9, "Remo con mancuerna a una mano", "Aislamiento dorsal unilateral", 2, "intermedio", "Mancuerna, banco", "1. Apoya rodilla y mano en un banco. 2. Sujeta una mancuerna con la otra mano. 3. Lleva el codo hacia arriba contrayendo el dorsal."),
        (10, "Peso muerto convencional", "Ejercicio compuesto de cadena posterior", 2, "avanzado", "Barra, discos", "1. Pies separados al ancho de caderas, barra sobre el empeine. 2. Inclínate y sujeta la barra con agarre mixto. 3. Extiende caderas y rodillas manteniendo la espalda recta."),

        # Piernas (3)
        (11, "Sentadilla con barra", "Rey de los ejercicios de piernas", 3, "intermedio", "Barra, rack", "1. Coloca la barra sobre los trapecios. 2. Separa los pies al ancho de hombros. 3. Baja flexionando rodillas y caderas hasta paralelo. 4. Vuelve a la posición inicial."),
        (12, "Prensa de piernas", "Ejercicio de cuádriceps y glúteos en máquina", 3, "principiante", "Máquina de prensa", "1. Siéntate en la máquina y coloca los pies en la plataforma. 2. Baja el peso flexionando las rodillas. 3. Extiende las piernas sin bloquear rodillas."),
        (13, "Extensiones de cuádriceps", "Aislamiento del cuádriceps", 3, "principiante", "Máquina de extensiones", "1. Siéntate en la máquina con los tobillos tras el rodillo. 2. Extiende las piernas completamente. 3. Baja controladamente."),
        (14, "Curl de femoral acostado", "Aislamiento de femorales", 3, "principiante", "Máquina de curl femoral", "1. Acuéstate boca abajo en la máquina con los talones bajo el rodillo. 2. Flexiona las rodillas llevando los talones hacia los glúteos. 3. Baja controladamente."),
        (15, "Zancadas con mancuernas", "Ejercicio unilateral para piernas y glúteos", 3, "intermedio", "Mancuernas", "1. Sujeta una mancuerna en cada mano. 2. Da un paso largo hacia adelante y flexiona ambas rodillas. 3. Vuelve a la posición inicial."),
        (16, "Sentadilla búlgara", "Ejercicio unilateral avanzado para piernas", 3, "avanzado", "Mancuernas, banco", "1. Coloca un pie atrás sobre un banco. 2. Sujeta mancuernas. 3. Flexiona la rodilla delantera hasta que el muslo quede paralelo al suelo."),

        # Hombros (4)
        (17, "Press militar con barra", "Ejercicio compuesto de hombros", 4, "intermedio", "Barra", "1. Sujeta la barra a la altura de los hombros con agarre prono. 2. Empuja hacia arriba hasta extender los brazos. 3. Baja controladamente."),
        (18, "Elevaciones laterales", "Aislamiento del deltoides lateral", 4, "principiante", "Mancuernas", "1. Sujeta una mancuerna en cada mano a los lados. 2. Eleva los brazos hacia los lados hasta la altura de los hombros. 3. Baja lentamente."),
        (19, "Elevaciones frontales", "Aislamiento del deltoides anterior", 4, "principiante", "Mancuernas o disco", "1. Sujeta mancuernas al frente de los muslos. 2. Eleva los brazos al frente hasta la altura de los hombros. 3. Baja controladamente."),
        (20, "Pájaro (face pull)", "Deltoides posterior y trapecio", 4, "intermedio", "Polea alta con cuerda", "1. Sujeta la cuerda de la polea alta con ambas manos. 2. Tira hacia la cara separando las manos. 3. Contrae los hombros posteriores."),

        # Bíceps (5)
        (21, "Curl con barra recta", "Ejercicio clásico de bíceps", 5, "principiante", "Barra recta", "1. Sujeta la barra con agarre supino. 2. Mantén los codos pegados al torso. 3. Flexiona los codos llevando la barra hacia los hombros."),
        (22, "Curl con mancuernas alternado", "Aislamiento de bíceps unilateral", 5, "principiante", "Mancuernas", "1. Sujeta una mancuerna en cada mano. 2. Alterna flexionando cada brazo llevando la mancuerna al hombro."),
        (23, "Curl martillo", "Trabaja bíceps y braquial", 5, "principiante", "Mancuernas", "1. Sujeta mancuernas con agarre neutro (palmas mirándose). 2. Flexiona los codos sin rotar las muñecas."),
        (24, "Curl en banco Scott (predicador)", "Aislamiento máximo del bíceps", 5, "intermedio", "Barra Z, banco Scott", "1. Coloca los brazos sobre el banco Scott. 2. Flexiona los codos llevando la barra hacia los hombros. 3. Baja controladamente sin extender del todo."),

        # Tríceps (6)
        (25, "Fondos en paralelas", "Ejercicio compuesto de tríceps y pecho", 6, "avanzado", "Barras paralelas", "1. Sujeta las barras con el cuerpo erguido. 2. Baja flexionando los codos. 3. Empuja hacia arriba extendiendo los codos."),
        (26, "Extensión de tríceps con polea", "Aislamiento de tríceps", 6, "principiante", "Polea alta con cuerda", "1. Sujeta la cuerda de la polea alta. 2. Mantén los codos pegados al torso. 3. Extiende los codos hacia abajo."),
        (27, "Patada de tríceps con mancuerna", "Aislamiento de tríceps unilateral", 6, "principiante", "Mancuerna", "1. Apoya rodilla y mano en un banco. 2. Con el brazo paralelo al suelo, extiende el codo hacia atrás."),
        (28, "Fondos en banco (dips de tríceps)", "Ejercicio de peso corporal para tríceps", 6, "principiante", "Banco", "1. Coloca las manos en el borde de un banco. 2. Baja el cuerpo flexionando los codos. 3. Empuja hacia arriba."),

        # Abdomen (7)
        (29, "Plancha abdominal", "Ejercicio isométrico de core", 7, "principiante", "ninguno", "1. Colócate en posición de plancha sobre antebrazos y puntillas. 2. Mantén el cuerpo en línea recta. 3. Aguanta la posición sin dejar caer la cadera."),
        (30, "Elevación de piernas colgado", "Trabajo intenso de abdominales inferiores", 7, "avanzado", "Barra de dominadas", "1. Cuélgate de la barra. 2. Eleva las piernas rectas hasta que queden paralelas al suelo. 3. Baja controladamente."),
        (31, "Crunch abdominal", "Ejercicio básico de abdomen", 7, "principiante", "ninguno", "1. Acuéstate boca arriba con rodillas flexionadas. 2. Eleva el torso contrayendo el abdomen. 3. Baja lentamente."),
        (32, "Russian twist", "Trabajo de oblicuos", 7, "principiante", "Disco o mancuerna", "1. Siéntate con las piernas elevadas y el torso inclinado. 2. Gira el torso llevando el peso de lado a lado."),

        # Glúteos (8)
        (33, "Puente de glúteos", "Aislamiento de glúteos", 8, "principiante", "ninguno", "1. Acuéstate boca arriba con rodillas flexionadas. 2. Eleva la cadera contrayendo los glúteos. 3. Baja controladamente."),
        (34, "Hip thrust con barra", "Máximo desarrollo de glúteos", 8, "intermedio", "Barra, banco", "1. Apoya la espalda en un banco, barra sobre la cadera. 2. Eleva la cadera contrayendo glúteos. 3. Baja controladamente."),
        (35, "Patada de glúteo en polea", "Aislamiento de glúteo unilateral", 8, "intermedio", "Polea baja con tobillera", "1. Colócate la tobillera y sujétate a la máquina. 2. Lleva la pierna hacia atrás contrayendo el glúteo."),
    ]
    c.executemany(
        """INSERT INTO exercises (id, name, description, muscle_group_id, difficulty, equipment, instructions)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        exercises,
    )

    # -- Rutinas predefinidas --
    routines = [
        (1, "Quema Grasa Full Body", "Circuito de cuerpo completo para máxima quema calórica", 1, "intermedio", 4, 1),
        (2, "Hipertrofia Pectoral", "Rutina enfocada en desarrollo del pecho", 2, "intermedio", 6, 1),
        (3, "Recomposición General", "Rutina equilibrada para recomposición corporal", 3, "intermedio", 8, 1),
    ]
    c.executemany(
        "INSERT INTO routines (id, name, description, goal_id, difficulty, duration_weeks, created_by) VALUES (?, ?, ?, ?, ?, ?, ?)",
        routines,
    )

    # -- Ejercicios de rutina --
    # Quema Grasa Full Body (día 1 y 2)
    re = [
        (1, 11, 1, 4, "15", 60, 1),   # Sentadilla
        (1, 10, 1, 3, "12", 60, 2),   # Peso muerto
        (1, 4, 1, 3, "15", 45, 3),    # Flexiones
        (1, 32, 1, 3, "20", 30, 4),   # Russian twist
        (1, 17, 1, 3, "12", 60, 5),   # Press militar
        (1, 1, 2, 4, "12", 60, 1),    # Press banca
        (1, 15, 2, 3, "12", 60, 2),   # Zancadas
        (1, 21, 2, 3, "12", 45, 3),   # Curl barra
        (1, 26, 2, 3, "12", 45, 4),   # Tríceps polea
        (1, 29, 2, 3, "30s", 30, 5),  # Plancha

        # Hipertrofia Pectoral (día 1 y 2)
        (2, 1, 1, 4, "8-10", 90, 1), # Press banca
        (2, 2, 1, 4, "10-12", 90, 2), # Press inclinado
        (2, 3, 1, 3, "12-15", 60, 3), # Aperturas
        (2, 4, 1, 3, "fallo", 60, 4), # Flexiones
        (2, 5, 2, 4, "8-10", 90, 1), # Press declinado
        (2, 17, 2, 3, "10-12", 60, 2), # Press militar
        (2, 26, 2, 3, "12-15", 45, 3), # Tríceps polea
        (2, 25, 2, 3, "10-12", 60, 4), # Fondos

        # Recomposición General (día 1 y 2)
        (3, 11, 1, 4, "12", 60, 1),  # Sentadilla
        (3, 1, 1, 3, "12", 60, 2),   # Press banca
        (3, 6, 1, 3, "10", 60, 3),   # Dominadas (o jalón)
        (3, 17, 1, 3, "12", 60, 4),  # Press militar
        (3, 21, 1, 3, "12", 45, 5),  # Curl barra
        (3, 26, 1, 3, "12", 45, 6),  # Tríceps polea
        (3, 29, 1, 3, "30s", 30, 7), # Plancha
        (3, 15, 2, 3, "12", 60, 1),  # Zancadas
        (3, 7, 2, 3, "12", 60, 2),   # Remo barra
        (3, 18, 2, 3, "15", 45, 3),  # Elevaciones laterales
        (3, 33, 2, 3, "15", 45, 4),  # Puente glúteos
        (3, 31, 2, 3, "20", 30, 5),  # Crunch
    ]
    c.executemany(
        "INSERT INTO routine_exercises (routine_id, exercise_id, day, sets, reps, rest_seconds, sort_order) VALUES (?, ?, ?, ?, ?, ?, ?)",
        re,
    )

    conn.commit()
    conn.close()
    print("Base de datos inicializada con datos de ejemplo.")
