from concurrent import futures
import logging

import grpc

from app.service.chatbot_service import ChatbotService
from app.service.chat_service import ChatService
from app.config import settings
from generated import chatbot_pb2_grpc

logger = logging.getLogger(__name__)


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    chat_service = ChatService()


    chatbot_pb2_grpc.add_ChatbotServiceServicer_to_server(
        ChatbotService(chat_service),
        server,
    )

    server.add_insecure_port(f"[::]:{settings.AI_PORT}")

    server.start()

    logger.info("gRPC server started on port %s", settings.AI_PORT)

    server.wait_for_termination()