from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Configuración institucional
API_TOKEN = "tu_api_token_de_clickup"
HEADERS = {"Authorization": API_TOKEN}

@app.route('/webhook', methods=['POST'])
def handle_clickup_webhook():
    data = request.json
    
    # 1. Extraer el Task ID y el ID del comentario
    task_id = data.get('task_id')
    comment_id = data.get('webhook_id') # O el campo específico del evento commentCreated
    
    # 2. Consultar el comentario para obtener la URL del archivo adjunto
    # Nota: Aquí usamos la API para ver los detalles del comentario y sus 'attachments'
    comment_url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    response = requests.get(comment_url, headers=HEADERS)
    
    if response.status_code == 200:
        comentarios = response.json().get('comments', [])
        # Lógica para encontrar el último adjunto del padre
        ultimo_comentario = comentarios[0] 
        if ultimo_comentario.get('attachments'):
            url_firma = ultimo_comentario['attachments'][0]['url']
            
            # 3. Integración: Subir el archivo al campo personalizado 'Firma Acudiente'
            # Aquí llamaríamos a la función de 'subir_firma_y_notificar' que diseñamos antes
            print(f"Procesando firma para la tarea: {task_id}")
            
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run(port=5000)
