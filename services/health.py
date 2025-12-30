from datetime import datetime
from proto import health_pb2, health_pb2_grpc

class HealthService(health_pb2_grpc.HealthServicer):
    def __init__(self, *args, **kwargs):
        self.epoch = datetime.now()

    def Ping(self, request, context):
        elapsed_time = datetime.now() - self.epoch
        return health_pb2.PingResponse(
            status = 'OK',
            uptime = f'{elapsed_time.total_seconds():.2f}s'
        )