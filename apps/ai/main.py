from app.logger import configure_logger
from app.grpc_server import serve


def main():
    configure_logger()
    serve()


if __name__ == "__main__":
    main()