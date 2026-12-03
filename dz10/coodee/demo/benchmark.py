import argparse
import asyncio
import time

import grpc

from . import demo_pb2, demo_pb2_grpc


async def one_request(stub, index: int, delay_ms: int):
    return await stub.Echo(
        demo_pb2.Request(
            text=f"request-{index}",
            delay_ms=delay_ms,
        )
    )


async def sequential(stub, requests: int, delay_ms: int) -> float:
    started = time.perf_counter()

    for index in range(requests):
        await one_request(stub, index, delay_ms)

    return time.perf_counter() - started


async def parallel(stub, requests: int, delay_ms: int) -> float:
    started = time.perf_counter()

    await asyncio.gather(
        *(one_request(stub, index, delay_ms) for index in range(requests))
    )

    return time.perf_counter() - started


async def run(
    address: str,
    requests: int,
    delay_ms: int,
) -> None:
    async with grpc.aio.insecure_channel(address) as channel:
        stub = demo_pb2_grpc.DemoServiceStub(channel)

        print("=== Benchmark: sequential vs parallel ===")
        print(f"requests={requests}, server delay={delay_ms} ms\n")

        try:
            sequential_time = await sequential(stub, requests, delay_ms)
            parallel_time = await parallel(stub, requests, delay_ms)
        except grpc.aio.AioRpcError as exc:
            print(
                f"gRPC error: {exc.code().name}: {exc.details()}"
            )
            return

        print(f"Sequential: {sequential_time:.4f} s")
        print(f"Parallel:   {parallel_time:.4f} s")

        if parallel_time > 0:
            print(f"Speedup:    {sequential_time / parallel_time:.2f}x")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--address", default="127.0.0.1:50051")
    parser.add_argument("--requests", type=int, default=10)
    parser.add_argument("--delay-ms", type=int, default=100)
    args = parser.parse_args()

    if args.requests <= 0:
        parser.error("--requests must be > 0")
    if args.delay_ms < 0:
        parser.error("--delay-ms must be >= 0")

    asyncio.run(
        run(
            address=args.address,
            requests=args.requests,
            delay_ms=args.delay_ms,
        )
    )


if __name__ == "__main__":
    main()
