import grpc

import service_pb2
import service_pb2_grpc


def main():
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = service_pb2_grpc.UserServiceStub(channel)
        try:
            print("Unary:")
            user = stub.GetUser(service_pb2.UserRequest(id=1), timeout=2.0)
            print(f"{user.id}: {user.name}")

            print("\nServer streaming:")
            for user in stub.ListUsers(service_pb2.UserRequest(), timeout=3.0):
                print(f"{user.id}: {user.name}")
        except grpc.RpcError as error:
            print(f"{error.code().name}: {error.details()}")


if __name__ == "__main__":
    main()
