import grpc
import logging
import signal
import time
import sys
from concurrent import futures

from services.health import HealthService
from proto import health_pb2_grpc

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("clustering-service")

def _add_services(server):
    health_pb2_grpc.add_HealthServicer_to_server(
        HealthService(), server
    )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    _add_services(server)

    server.add_insecure_port("[::]:50051")
    server.start()
    
    logger.info("Clustering Service gRPC server running on port 50051")

    def shutdown(signum, frame):
        logger.info(f"Received signal {signum}. Shutting down gracefully...")

        server.stop(grace=5)

        logger.info("gRPC server stopped")
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        shutdown(signal.SIGINT, None)

if __name__ == '__main__':
    serve()