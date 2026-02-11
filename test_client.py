import grpc
import test_pb2
import test_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:50052') as channel:
        stub = test_pb2_grpc.SquareServiceStub(channel)
        
        number = 88
        request = test_pb2.Number(input=number)

        response = stub.sqaure(request)

        print(f"The sqaure of {number} is {response.response}")

if __name__ == "__main__":    
    run()   


#To get grpc file:
#python -m grpc_tools.protoc -I./protos protos/test.proto --python_out=. --grpc_python_out=.

#OR

#python3 -m grpc_tools.protoc -I./protos protos/test.proto --python_out=. --grpc_python_out=.