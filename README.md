# mistral-flask
CodeDocAI es una mini-webapp desarrollada con Flask que utiliza la API de Mistral AI para generar documentación 
técnica a partir de fragmentos de código.
El sistema detecta automáticamente el lenguaje del código (Python, Java, JavaScript, C#, etc.) y produce la 
documentación correspondiente en el formato estándar del lenguaje (docstring, Javadoc, JSDoc, XML docs…).

El usuario puede además elegir el idioma de salida mediante un selector del formulario (código ISO-639-1, 
actualmente `es` o `en`).

## INSTRUCCIONES

1. El usuario introduce un fragmento de código en la interfaz web.
2. Selecciona el idioma de salida (es/en).
3. La aplicación construye un prompt especializado que:
   - valida si el contenido es realmente código
   - detecta el lenguaje
   - genera SOLO documentación
   - usa el idioma solicitado
   - bloquea usos incorrectos (preguntas meta, texto sin código, etc.)
4. El servidor envía el prompt a la API de Mistral usando por defecto el modelo `codestral-latest` ya que es más 
   adecuado para el contexto de esta herramienta y, al ser menos demandado, se evitan errores 429, aunque es 
   configurable.
5. Se aplica una política de reintentos con backoff exponencial para evitar errores 429.
6. El resultado se renderiza como HTML y se muestra al usuario. Se ha incluido un spinner visual que se muestra 
   mientras se procesa la petición.

## CONFIGURACIÓN

Crear un archivo `.env` con :
```
MISTRAL_API_KEY=TU_API_KEY
MISTRAL_API_RETRIES=5
MISTRAL_MODEL=mistral-medium-latest
```
