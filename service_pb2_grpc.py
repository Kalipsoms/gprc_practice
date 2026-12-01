import grpc

import service_pb2


class UserServiceStub:
    def __init__(self, channel):
        self.GetUser = channel.unary_unary(
            "/users.UserService/GetUser",
            request_serializer=service_pb2.UserRequest.SerializeToString,
            response_deserializer=service_pb2.UserReply.FromString,
        )
        self.ListUsers = channel.unary_stream(
            "/users.UserService/ListUsers",
            request_serializer=service_pb2.UserRequest.SerializeToString,
            response_deserializer=service_pb2.UserReply.FromString,
        )


class UserServiceServicer:
    def GetUser(self, request, context):
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "Method not implemented")

    def ListUsers(self, request, context):
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "Method not implemented")


def add_UserServiceServicer_to_server(servicer, server):
    handlers = {
        "GetUser": grpc.unary_unary_rpc_method_handler(
            servicer.GetUser,
            request_deserializer=service_pb2.UserRequest.FromString,
            response_serializer=service_pb2.UserReply.SerializeToString,
        ),
        "ListUsers": grpc.unary_stream_rpc_method_handler(
            servicer.ListUsers,
            request_deserializer=service_pb2.UserRequest.FromString,
            response_serializer=service_pb2.UserReply.SerializeToString,
        ),
    }
    server.add_generic_rpc_handlers((grpc.method_handlers_generic_handler("users.UserService", handlers),))
