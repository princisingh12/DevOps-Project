"""
send_metrics.py
----------------
Sends CPU, Memory, and Network usage metrics to Graphite (Carbon) every 10 seconds,
so Grafana has real data to plot on the dashboard.

Requirements:
    pip install psutil

Run:
    python send_metrics.py
(Leave this running in a separate terminal while you take your Grafana/Graphite screenshots.)
"""

import socket
import time
import psutil

CARBON_SERVER = "localhost"
CARBON_PORT = 2003
DELAY = 10  # seconds between each metric push


def send_metric(sock, path, value, timestamp):
    message = f"{path} {value} {timestamp}\n"
    sock.sendall(message.encode("utf-8"))


def main():
    print(f"Sending metrics to Graphite at {CARBON_SERVER}:{CARBON_PORT} every {DELAY}s ...")
    while True:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((CARBON_SERVER, CARBON_PORT))

            timestamp = int(time.time())
            cpu = psutil.cpu_percent(interval=1)
            mem = psutil.virtual_memory().percent
            net = psutil.net_io_counters()

            send_metric(sock, "abcwebsite.system.cpu_percent", cpu, timestamp)
            send_metric(sock, "abcwebsite.system.memory_percent", mem, timestamp)
            send_metric(sock, "abcwebsite.system.network.bytes_sent", net.bytes_sent, timestamp)
            send_metric(sock, "abcwebsite.system.network.bytes_recv", net.bytes_recv, timestamp)

            sock.close()
            print(f"[{timestamp}] cpu={cpu}% mem={mem}% sent={net.bytes_sent} recv={net.bytes_recv}")
        except ConnectionRefusedError:
            print("Could not connect to Graphite. Is the container running? Retrying in 10s...")
        except Exception as e:
            print(f"Error sending metrics: {e}")

        time.sleep(DELAY)


if __name__ == "__main__":
    main()
