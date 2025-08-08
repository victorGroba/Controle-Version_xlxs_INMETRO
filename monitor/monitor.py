import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import requests
import os

PASTA_MONITORADA = r'c:/caminho/para/pasta_compartilhada'
API_UPLOAD_URL = 'http://localhost:5000/api/upload'

class Handler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith('.xlsx'):
            print(f'Arquivo modificado: {event.src_path}')
            with open(event.src_path, 'rb') as f:
                files = {'file': (os.path.basename(event.src_path), f)}
                try:
                    r = requests.post(API_UPLOAD_URL, files=files)
                    print('Upload realizado, status:', r.status_code)
                except Exception as e:
                    print('Erro no upload:', e)

if __name__ == "__main__":
    event_handler = Handler()
    observer = Observer()
    observer.schedule(event_handler, PASTA_MONITORADA, recursive=False)
    observer.start()
    print(f'Monitorando pasta {PASTA_MONITORADA}')
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
