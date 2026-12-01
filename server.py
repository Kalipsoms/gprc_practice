import time
from concurrent import futures

import grpc

import service_pb2
import service_pb2_grpc


USERS = {1: "Анна", 2: "Иван", 3: "Мария"}


class UserService(service_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        if request.id <= 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "Некорректный ID")
        if request.id not in USERS:
            context.abort(grpc.StatusCode.NOT_FOUND, "Пользователь не найден")
        time.sleep(0.5)
        return service_pb2.UserReply(id=request.id, name=USERS[request.id])

    def ListUsers(self, request, context):
        for user_id, name in USERS.items():
            if not context.is_active():
                return
            time.sleep(0.2)
            if not context.is_active():
                return
            yield service_pb2.UserReply(id=user_id, name=name)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port("127.0.0.1:50051")
    server.start()
    print("Сервер запущен: 127.0.0.1:50051", flush=True)
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        server.stop(0).wait()


if __name__ == "__main__":
    serve()
