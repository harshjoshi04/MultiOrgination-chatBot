from generated import chatbot_pb2
from generated import chatbot_pb2_grpc
from app.service.chat_service import ChatService

class ChatbotService(chatbot_pb2_grpc.ChatbotServiceServicer):

    def __init__(self, chat_service: ChatService):
        self.chat_service = chat_service

    def Health(self, request, context):
        return chatbot_pb2.HealthResponse(
            status="SERVING",
            version="1.0.0",
        )
    def Chat(self,request,context):
        response = self.chat_service.chat(request.message)
        return chatbot_pb2.ChatResponse(
            message=response
        )