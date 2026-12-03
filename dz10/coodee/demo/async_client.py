import asyncio
import grpc

from . import demo_pb2, demo_pb2_grpc


async def run(address: str = "127.0.0.1:50051") -> None:
    async with grpc.aio.insecure_channel(address) as channel:
        stub = demo_pb2_grpc.DemoServiceStub(channel)

        print("=== Unary RPC with async/await ===")
        try:
            reply = await stub.Echo(
                demo_pb2.Request(
                    text="hello from async client",
                    delay_ms=100,
                )
            )
            print(
                f"text={reply.text!r}, sequence={reply.sequence}, "
                f"timestamp={reply.server_timestamp_ms}"
            )
        except grpc.aio.AioRpcError as exc:
            print(
                f"Unary RPC error: {exc.code().name}: "
                f"{exc.details()}"
            )

        print("\n=== Server streaming RPC with async for ===")
        try:
            call = stub.Stream(
                demo_pb2.Request(
                    text="hello from async stream",
                    delay_ms=100,
                )
            )
            async for reply in call:
                print(
                    f"text={reply.text!r}, sequence={reply.sequence}, "
                    f"timestamp={reply.server_timestamp_ms}"
                )
        except grpc.aio.AioRpcError as exc:
            print(
                f"Streaming RPC error: {exc.code().name}: "
                f"{exc.details()}"
            )


if __name__ == "__main__":
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        print("\nClient stopped.")
