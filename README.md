# Encuesta para Ideas de Proyecto en Python (POO)

##  Propósito

Que los estudiantes apliquen conceptos básicos de Programación Orientada a Objetos (POO) en Python —**clases, objetos, atributos y métodos**— para diseñar un programa que:

- Recoja información mediante una encuesta a sus compañeros.
- Organice y muestre los resultados.
- Sirva como insumo para definir proyectos futuros de la asignatura.

------

##  Requisitos de la tarea

- **Mínimo 3 preguntas** en la encuesta
   *Ejemplos:* “¿Qué tema prefieres para el proyecto?”, “¿Sabes trabajar en equipo?”, “¿Conoces alguna librería de Python?”
- **Recolectar mínimo 10 respuestas** (entre compañeros).
- **Programa de consola** (interactivo con `input`).
- **Salida organizada** (tabulada o listada).

------

##  Diseño del programa

### Clase principal: `Encuesta`

**Atributos**

- `preguntas` → lista con los textos de las preguntas.
- `respuestas` → colección de respuestas por estudiante (p. ej., lista de diccionarios).

**Métodos**

- `agregar_respuesta()` → pide por consola y guarda la respuesta de un estudiante.
- `mostrar_resultados()` → imprime todas las respuestas registradas.
- `resumen()` → cuenta cuántos eligieron cada opción (cuando aplique).

### Clase auxiliar (opcional): `Estudiante`

**Atributos**

- `nombre`, `edad`, `respuesta_proyecto` (o un diccionario `respuestas`).
   **Uso**
- Practicar instanciación de objetos y almacenamiento de sus respuestas.

------

## 📂 Estructura sugerida del proyecto

```
encuestaproyecto/
├─ README.md
├─ encuesta.py            
```

------

##  Cómo ejecutar

1. Asegúrate de tener **Python 3** instalado.

2. En una terminal, ubícate en la carpeta del proyecto.

3. Ejecuta:

   ```
   python3 encuesta.py
   ```

4. Sigue las instrucciones en pantalla para ingresar las respuestas de los estudiantes.



------

##  Autor

**Alejandro Agudelo Marentes** — Proyecto de práctica POO en Python.