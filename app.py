import grpc
import odservice_pb2_grpc, odservice_pb2
import grpc.aio
import asyncio
import io


# when video is comming from the client and stored at client server
# async def msg_generator(file_path, model_name):
#     with open(file_path, 'rb') as f:
#         chunk_size = 1024 * 1024  # 1MB chunks
#         while chunk := f.read(chunk_size):
#             yield odservice_pb2.ImageRequest(image_file=chunk, model=model_name)


async def msg_generator(file_obj, model_name):
    chunk_size = 1024 * 1024
    file_obj.seek(0)  # rewind to beginning
    while chunk := file_obj.read(chunk_size):
        yield odservice_pb2.ImageRequest(image_file=chunk, model=model_name)



async def upload_image_to_grpc(file_path, model_name,port):
    """
    Handles the gRPC communication and uploads the video using the provided generator.
    """
    async with grpc.aio.insecure_channel(port) as channel:
        stub = odservice_pb2_grpc.OdServiceStub(channel)
        response = await stub.UploadImage(msg_generator(file_path, model_name))
    return response


async def send_log_entry_to_grpc(log_message, port):
    async with grpc.aio.insecure_channel(port) as channel:
        stub = odservice_pb2_grpc.OdServiceStub(channel)
        
        # Send the log entry to the server
        response = await stub.SendLogEntry(log_message)

        # Check for a successful response
        if response.success:
            print("Log entry successfully sent to the server.")
        else:
            print(f"Failed to send log entry: ")
            print(response.message)
            return response
        
        return response


async def run():
    
    model_name = 'lp-yolov5n.pt'
    file_path = "C:\\Users\\12514\\Desktop\\LicensePlateDetectorGRPC\\client\\data\\testBL.jpg"
    with open(file_path, 'rb') as f:
        in_memory_file = io.BytesIO(f.read())
    response = await upload_image_to_grpc(in_memory_file, model_name, "34.70.168.127:50051")
    print(response)

if __name__ == '__main__':
    asyncio.run(run())
