from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder

_sym_db = _symbol_database.Default()

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x10proto/demo.proto\x12\x0fgrpc_async_demo")\n\x07Request\x12\x0c\n\x04text\x18\x01 \x01(\t\x12\x10\n\x08delay_ms\x18\x02 \x01(\x05"D\n\x05Reply\x12\x0c\n\x04text\x18\x01 \x01(\t\x12\x10\n\x08sequence\x18\x02 \x01(\x05\x12\x1b\n\x13server_timestamp_ms\x18\x03 \x01(\x032\x85\x01\n\x0bDemoService\x128\n\x04Echo\x12\x18.grpc_async_demo.Request\x1a\x16.grpc_async_demo.Reply\x12<\n\x06Stream\x12\x18.grpc_async_demo.Request\x1a\x16.grpc_async_demo.Reply0\x01b\x06proto3')

_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
_builder.BuildTopDescriptorsAndMessages(
    DESCRIPTOR, "src.grpc_async_demo.demo_pb2", globals()
)
