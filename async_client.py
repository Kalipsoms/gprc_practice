import asyncio
import time

import grpc

import service_pb2
import service_pb2_grpc


async def get_user(stub, user_id):
    request = service_pb2.UserRequest(id=user_id)
    reply = await stub.GetUser(request, timeout=2.0)
    return reply.name


async def main():
    async with grpc.aio.insecure_channel("127.0.0.1:50051") as channel:
        stub = service_pb2_grpc.UserServiceStub(channel)
        user_ids = [1, 2, 3]
        try:
            await asyncio.wait_for(channel.channel_ready(), timeout=2.0)

            start = time.perf_counter()
            sequential = []
            for user_id in user_ids:
                sequential.append(await get_user(stub, user_id))
            sequential_time = time.perf_counter() - start

            start = time.perf_counter()
            parallel = await asyncio.gather(
                *(get_user(stub, user_id) for user_id in user_ids)
            )
            parallel_time = time.perf_counter() - start

            print("Последовательно:", ", ".join(sequential))
            print(f"Время: {sequential_time:.3f} с")
            print("\nПараллельно:", ", ".join(parallel))
            print(f"Время: {parallel_time:.3f} с")
            print(f"\nУскорение: {sequential_time / parallel_time:.2f}x")
        except grpc.aio.AioRpcError as error:
            print(f"{error.code().name}: {error.details()}")
        except asyncio.TimeoutError:
            print("Не удалось подключиться к серверу")


if __name__ == "__main__":
    asyncio.run(main())
