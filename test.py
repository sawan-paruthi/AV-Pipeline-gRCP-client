import grpc
import asyncio

async def test_channel():
    try:
        channel = grpc.aio.insecure_channel("34.70.168.127:50051")
        
        # Wait for channel to be READY (tries to connect)
        await channel.channel_ready()
        print("Connection successful: gRPC channel is READY")

    except Exception as e:
        print("Connection failed:", e)

asyncio.run(test_channel())
