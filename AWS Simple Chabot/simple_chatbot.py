import json 
import re
from datetime import datetime


"""
    AWS Lambda handler for a simple chatbot.
    Reponds to user message with predefined patterns.
"""
def lambda_handler(event, context):
    try :
        body = json.loads(event.get('body', '{}'))
        user_message = body.get('message', '').lower().strip()
    except :
        return {
            'statusCode' : 400,
            'headers' : {
                'Content-Type' : 'application/json',
                'Access-Control-Allow-Origin' : '*'
            },
            'body' : json.dumps({'error' : 'Invalid request format'})
        }
    
    response_text = generate_response(user_message)

    return{
        'statusCode' : 200,
        'headers' :{
            'Content-Type' : 'application/json',
            'Access-Control-Allow-Origin' : '*'
        },
        'body' : json.dumps({
            'message' : response_text,
            'timestamp' : datetime.utcnow().isoformat()
        })
    }

"""
Generate a response based on the user's message.
"""
def generate_response(message): 

    if re.search(r'\b(hi|hello|hey|greetings)\b', message):
        return "Hello! How can I help you today?"
    
    if re.search(r'\b(help|assist|support)\b', message) :
        return "I'm here to help! You can ask me about the weather, time, or just chat with me."

    if re.search(r'\b(time|clock|what time)\b', message):
        current_time = datetime.utcnow().strftime('%H:%M UTC')
        return f"The current time is {current_time}"
    
    if re.search(r'\b(weathe|temperature|forecast)\b', message) : 
        return "I don't have real-time weather data, but I hope it's nice where you are!"
    
    if re.search(r'\b(your name|who are you|what are you)\b', message):
        return "I'm a simple chatbot running on AWS Lambda. Nice to meet you!"
    
    if re.search(r"\b(bye|goodbye|see you|farewell)\b", message):
        return "Goodbye! Have a great day!"
    
    if re.search(r'\b(thank|thanks|appreciated)\b', message):
        return
    return "I'm not sure how to respond to that. Try asking me about the time, weather, or just say hello!"
