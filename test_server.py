import grpc
import test_pb2
import test_pb2_grpc
from concurrent import futures

class SquareServiceServicer(test_pb2_grpc.SquareServiceServicer):
    def sqaure(self, request, context):
        result = request.input * request.input
        return test_pb2.Result(response=result)


def main():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    test_pb2_grpc.add_SquareServiceServicer_to_server(SquareServiceServicer(), server)
    print("Server Started Yaay!")
    server.add_insecure_port('localhost:50052')
    server.start()
    server.wait_for_termination()

main()