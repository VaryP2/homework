import unittest

from src.grpc_async_demo import demo_pb2


class ProtoContractTest(unittest.TestCase):
    def test_request_roundtrip(self):
        original = demo_pb2.Request(text="hello", delay_ms=42)
        restored = demo_pb2.Request.FromString(original.SerializeToString())

        self.assertEqual(restored.text, "hello")
        self.assertEqual(restored.delay_ms, 42)

    def test_reply_roundtrip(self):
        original = demo_pb2.Reply(
            text="reply",
            sequence=3,
            server_timestamp_ms=123456,
        )
        restored = demo_pb2.Reply.FromString(original.SerializeToString())

        self.assertEqual(restored.text, "reply")
        self.assertEqual(restored.sequence, 3)
        self.assertEqual(restored.server_timestamp_ms, 123456)


if __name__ == "__main__":
    unittest.main()
