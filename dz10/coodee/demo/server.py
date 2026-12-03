from concurrent import futures
import time

import grpc

from . import demo_pb2, demo_pb2_grpc


class DemoService(demo_pb2_grpc.DemoServiceServicer):
    """Синхронный gRPC-сервер с unary и server-streaming RPC."""

    @staticmethod
    def _sleep(delay_ms: int) -> None:
        if delay_ms > 0:
            time.sleep(delay_ms / 1000)

    def Echo(self, request, context):
        if request.delay_ms < 0:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "delay_ms must be >= 0",
            )

        self._sleep(request.delay_ms)

        return demo_pb2.Reply(
            text=f"echo: {request.text}",
            sequence=1,
            server_timestamp_ms=int(time.time() * 1000),
        )

    def Stream(self, request, context):
        if request.delay_ms < 0:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "delay_ms must be >= 0",
            )

        for sequence in range(1, 4):
            self._sleep(request.delay_ms)
            yield demo_pb2.Reply(
                text=f"stream: {request.text}",
                sequence=sequence,
                server_timestamp_ms=int(time.time() * 1000),
            )


def serve(host: str = "127.0.0.1", port: int = 50051) -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    demo_pb2_grpc.add_DemoServiceServicer_to_server(DemoService(), server)

    address = f"{host}:{port}"
    server.add_insecure_port(address)
    server.start()

    print(f"gRPC server started on {address}")
    print("Press Ctrl+C to stop.")

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        print("\nStopping server...")
        server.stop(grace=1)


if __name__ == "__main__":
    serve()
