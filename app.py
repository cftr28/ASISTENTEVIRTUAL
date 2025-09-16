from flask import Flask, request, jsonify, render_template

# Indicamos la carpeta de archivos estáticos
app = Flask(__name__, static_folder='static')

# Diccionario de respuestas
respuestas = {
    "modalidad": "La carrera se dicta en modalidad presencial.",
    "precio": "El costo depende del programa. Puedes consultar en admisiones.",
    "requisitos": "Necesitas tu título de bachiller, copia de cédula y llenar el formulario de inscripción.",
    "inicio": "El próximo periodo académico inicia en octubre.",
    "becas": "Sí, hay becas disponibles para estudiantes con buen rendimiento académico.",
    "inscripción": "Puedes inscribirte en línea a través del portal institucional o presencialmente en la oficina de admisiones.",
    "duración": "La carrera tiene una duración aproximada de 4 años, dividida en 8 semestres.",
    "horarios": "Las clases se imparten de lunes a viernes en horario matutino y vespertino.",
    "título": "Al finalizar la carrera obtendrás el título de Ingeniero/a en la especialidad correspondiente.",
    "prácticas": "Sí, el programa incluye prácticas preprofesionales en instituciones públicas y privadas.",
    "certificados": "Se entregan certificados por cada módulo aprobado y al finalizar el programa.",
    "virtual": "Actualmente no contamos con modalidad virtual para esta carrera.",
    "presencial": "La modalidad presencial incluye clases en aula, laboratorios y actividades prácticas.",
    "matrícula": "La matrícula se realiza en línea o presencialmente durante el periodo de inscripción.",
    "documentos": "Debes presentar copia de cédula, título de bachiller, fotos tamaño carnet y formulario de inscripción.",
    "convalidación": "Sí, puedes convalidar materias cursadas en otras instituciones previa evaluación académica.",
    "descuentos": "Existen descuentos por pronto pago y convenios institucionales. Consulta en caja.",
    "contacto": "Puedes comunicarte al correo info@institucion.edu o al número 099-123-4567.",
    "campus": "El campus principal está ubicado en Loja, con instalaciones modernas y laboratorios equipados.",
    "uniforme": "No es obligatorio el uso de uniforme, pero se recomienda vestimenta formal en prácticas.",
    "biblioteca": "La institución cuenta con biblioteca física y virtual disponible para todos los estudiantes.",
    "idiomas": "Ofrecemos cursos de inglés como parte del plan de estudios.",
    "graduación": "La ceremonia de graduación se realiza en julio y diciembre de cada año.",
    "evaluación": "Las evaluaciones incluyen exámenes, trabajos prácticos y participación en clase.",
    "financiamiento": "Puedes acceder a planes de financiamiento directo o mediante instituciones aliadas.",
    "transporte": "Contamos con servicio de transporte institucional en rutas específicas.",
    "alimentación": "El campus ofrece servicio de cafetería con menú variado y precios accesibles."
}


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/preguntar", methods=["POST"])
def preguntar():
    pregunta = request.json["mensaje"].lower()
    for clave in respuestas:
        if clave in pregunta:
            return jsonify({"respuesta": respuestas[clave]})
    return jsonify({"respuesta": "No tengo esa información, pero puedes escribir a info@institucion.edu"})

if __name__ == "__main__":
    app.run(debug=True)
