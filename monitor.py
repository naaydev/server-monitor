#!/usr/bin/env python3
import psutil
import time
import sys

def monitor_server(host='localhost', port=25565):
    print(f'Monitoring {host}:{port}')
    print('Press Ctrl+C to stop\n')
    
    while True:
        try:
            connect = psutil.NET_CONNECTION()
            connections = [c for c in connect if c.raddr and c.raddr.host == host]
            
            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            players = len(connections)
            
            print(f'[{time.strftime("%H:%M:%S")}] CPU: {cpu}% | RAM: {ram}% | Players: {players}')
            
            if players == 0:
                print('⚠️ Server offline!')
            
            time.sleep(5)
        except KeyboardInterrupt:
            print('\nStopped')
            break
        except Exception as e:
            print(f'Error: {e}')
            time.sleep(5)

if __name__ == '__main__':
    host = sys.argv[1] if len(sys.argv) > 1 else 'localhost'
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 25565
    monitor_server(host, port)