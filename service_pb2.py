from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder


DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\rservice.proto\x12\x05users"\x1d\n\x0bUserRequest\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id"/\n\tUserReply\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id\x12\x12\n\x04name\x18\x02 \x01(\tR\x04name2s\n\x0bUserService\x12/\n\x07GetUser\x12\x12.users.UserRequest\x1a\x10.users.UserReply\x123\n\tListUsers\x12\x12.users.UserRequest\x1a\x10.users.UserReply0\x01b\x06proto3')
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, "service_pb2", globals())
