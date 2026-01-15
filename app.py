from flask import Flask, request, jsonify
from services.waha import Waha

app = Flask(__name__)

@app.route('/chatbot/', methods = ['POST'])
def webhook():
    data = request.json
    print(f'EVENTO RECEBIDO: {data}')
    waha = Waha()
    chat_id = data['payload']['from']
    waha.send_message(
        chat_id=chat_id,
        message='Resposta Automática: Estou em dia de Estudo fazendo teste de um boot de whatsapp'
        )
    return jsonify({'status':'success'}),200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)