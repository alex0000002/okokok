import socket

def get_local_ip():
    """Get the local IP address of the computer"""
    try:
        # Connect to a remote address to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

if __name__ == "__main__":
    print(f"Local IP address: {get_local_ip()}")
    print("Make sure to run the server with: uvicorn app.main:app --reload --host 0.0.0.0")