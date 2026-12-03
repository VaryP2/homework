import grpc

from . import demo_pb2, demo_pb2_grpc


def run(address: str = "127.0.0.1:50051") -> None:
    with grpc.insecure_channel(address) as channel:
        stub = demo_pb2_grpc.DemoServiceStub(channel)

        print("=== Unary RPC ===")
        reply = stub.Echo(
            demo_pb2.Request(text="hello from sync client", delay_ms=100)
        )
        print(
            f"text={reply.text!r}, sequence={reply.sequence}, "
            f"timestamp={reply.server_timestamp_ms}"
        )

        print("\n=== Server streaming RPC ===")
        replies = stub.Stream(
            demo_pb2.Request(text="hello from sync stream", delay_ms=100)
        )
        for reply in replies:
            print(
                f"text={reply.text!r}, sequence={reply.sequence}, "
                f"timestamp={reply.server_timestamp_ms}"
            )


if __name__ == "__main__":
    try:
        run()
    except grpc.RpcError as exc:
        print(f"gRPC error: {exc.code().name}: {exc.details()}")
