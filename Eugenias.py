preguntas = [
    {"pregunta":"El rio mas largo es el Amazonas.","respuesta":"V"},
    {"pregunta":"La capital de Francia es Berlin.","respuesta":"F"},
    {"pregunta":"Asia es el continente mas grande.","respuesta":"V"},
    {"pregunta":"La capital de Canada es Toronto","respuesta":"F"},
    {"pregunta":"El monte Everest esta en Nepal y China","respuesta":"V"},
    {"pregunta":"Argentina tiene fronteras con 6 paises","respuesta":"F"},
    {"pregunta":"El desierto de del Sahara es el desierto mas grande del mundo","respuesta":"F"},
    {"pregunta":"El mar muerto es un mar","respuesta":"F"},
    {"pregunta":"La ciudad mas poblada del mundo es Tokyo","respuesta":"V"},
    {"pregunta":"Brasil es el pais mas grande de sudamerica","respuesta":"V"},
    {"pregunta":"La estatua se encuentra en China","respuesta":"F"},
    {"pregunta":"La capital de Italia es Venecia","respuesta":"F"},
    {"pregunta":"Machu Picchu se encuentra en Mexico","respuesta":"F"},
]
def jugar ():
    puntaje = 0
    print("Bienvenido al juego de verdadero o falso")
    print("Escribe 'V' para verdadero o 'F' para falso\n")
    for i, item in enumerate(preguntas):
        print(f"pregunta{i+1}:{item['pregunta']}")
        respuesta = input ("Tu respuesta(v/f):").strip().upper()
        if respuesta not in ['V','F']:
            print("Respuesta invalida.Se considera incorrecta")
            continue
        if respuesta==item['respuesta']:
            print("!correcto!\n")
            puntaje+=1

        else:
            print(f"Incorrecto.La respuesta era {item ['respuesta']}\n")
            print(f"juego terminado.Tu puntaje fue {puntaje} de {len(preguntas)}.")
    print("Termino el juego<")
jugar()
