from utilities import LLM_response
from flask import Flask, render_template, request
import markdown

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html', val='')

@app.route('/documentar', methods=['POST'])
def generate_recipe():
    if request.method == 'POST':
        codigo = request.form.get('codigo', '').strip()
        idioma = request.form.get('idioma', '').strip()
        
        # Comprobamos que tenemos los datos necesarios
        if not codigo or codigo == '':
            return render_template('home.html', 
                val='Por favor, introduce el código para generar la documentación.')
        
        # Solicitamos la generación de receta a Mistral AI
        try:
            documentacion = LLM_response(codigo, idioma)
            
            # Temporalmente mostramos por consola la respuesta
            print("=" * 50)
            print("DOCUMENTACION GENERADA:")
            print(documentacion)
            print("=" * 50)
            
            # Convertir markdown a HTML
            docu_html = markdown.markdown(
                documentacion,
                extensions=['extra', 'nl2br', 'sane_lists']
            )
            
            # Mostrar html con el resultado
            return render_template('home.html',
                codigo_input=codigo,
                idioma_input=idioma,
                val=docu_html)
                
        except Exception as e:
            return render_template('home.html',
                val=f'Error al generar la receta: {str(e)}. Por favor, inténtalo de nuevo.')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)