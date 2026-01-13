from simple_chatbot import lambda_handler
import json
event = {
    'body':  json.dumps({"message": "What time is it now!"})
}

response = lambda_handler(event, {})

body = json.loads(response['body'])
print(body['message'])  # Expected output: "Hello! How can I help you today?"