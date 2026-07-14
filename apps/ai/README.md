uv run --project apps/ai python -m grpc_tools.protoc -I=proto --python_out=apps/ai/generated --grpc_python_out=apps/ai/generated proto/chatbot.proto

command to generate proto 