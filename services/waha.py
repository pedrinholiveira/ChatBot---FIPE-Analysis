import requests

class Waha:
    def __init__(self):
        self.__api_url = 'http://wpp_bot_waha:3000' 

    def send_message(self, chat_id, message):
            url = f'{self.__api_url}/api/sendText'
            
            headers = {
                'Content-Type': 'application/json',
                'X-Api-Key': 'fd072f104edf4a0983cd14c5a075bf4c' 
            }
            payload = {
                'session': 'default',
                'chatId': chat_id,
                'text': message
            }
            response = requests.post(url=url, json=payload, headers=headers)
            print(f"RESPOSTA DO WAHA: {response.status_code} - {response.text}") 
            return response