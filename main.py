from app import *
import time
import requests
import json
from config import SERVICE_MODEL_CONFIG


async def upload_data(model_name, file_path, port):
    with open(file_path, 'rb') as f:
        in_memory_file = io.BytesIO(f.read())
    start_time = time.time()
    response = await upload_image_to_grpc(in_memory_file, model_name, port)
    end_time = time.time()

    response_time = round((end_time-start_time)*1000,4)

    ip_address = requests.get("https://api.ipify.org").text

    log_message = odservice_pb2.LogEntry(
            success = response.success,
            message = response.message,
            service_name = model_name,
            ip_address = ip_address,
            process_time = response.process_time,
            grpc_response_time = response_time,
            total_response_time = response_time,
            throughput = response.throughput,
            power = response.power,
            cpu_utilized = response.cpu_utilized,
            memory_utilized = response.memory_utilized
        )
    print(f"upload data request status: {response.success}")
    print(f"message: {response.message}")

    #sending logs to server
    log_response = await send_log_entry_to_grpc(log_message, port)

    return response



async def main():

    for service_name, service_data in SERVICE_MODEL_CONFIG.items():
        print("====================================================================")
        print(f"currently running service: {service_name}")
        print("====================================================================")
        file_path = service_data["file_path"]
        port = service_data['port']
        for model in service_data["models"]:
            print(f"\nRunning model '{model}' on service {port} with file '{file_path}'")
            response = await upload_data(model, file_path, port)

            try:
                msg_dict = json.loads(response.message)
                pretty_msg = json.dumps(msg_dict, indent=4)
                print("message:\n", pretty_msg)
            except json.JSONDecodeError:
                print("Raw message:\n", response)


if __name__ == "__main__":
    asyncio.run(main())


