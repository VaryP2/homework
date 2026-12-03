import grpc

from . import demo_pb2 as demo__pb2


class DemoServiceStub:
    def __init__(self, channel):
        self.Echo = channel.unary_unary(
            "/grpc_async_demo.DemoService/Echo",
            request_serializer=demo__pb2.Request.SerializeToString,
            response_deserializer=demo__pb2.Reply.FromString,
        )
        self.Stream = channel.unary_stream(
            "/grpc_async_demo.DemoService/Stream",
            request_serializer=demo__pb2.Request.SerializeToString,
            response_deserializer=demo__pb2.Reply.FromString,
        )


class DemoServiceServicer:
    def Echo(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Echo")

    def Stream(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Stream")


def add_DemoServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {
        "Echo": grpc.unary_unary_rpc_method_handler(
            servicer.Echo,
            request_deserializer=demo__pb2.Request.FromString,
            response_serializer=demo__pb2.Reply.SerializeToString,
        ),
        "Stream": grpc.unary_stream_rpc_method_handler(
            servicer.Stream,
            request_deserializer=demo__pb2.Request.FromString,
            response_serializer=demo__pb2.Reply.SerializeToString,
        ),
    }
    generic_handler = grpc.method_handlers_generic_handler(
        "grpc_async_demo.DemoService",
        rpc_method_handlers,
    )
    server.add_generic_rpc_handlers((generic_handler,))
