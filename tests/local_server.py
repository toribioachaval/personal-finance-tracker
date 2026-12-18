from contextlib import contextmanager
from pathlib import Path
import os
import shutil
import subprocess
import time
from urllib.request import urlopen

@contextmanager
def local_server():
    root = Path(__file__).resolve().parents[1]
    env = dict(os.environ, OPENAI_API_KEY='')
    process = subprocess.Popen(['node', 'server.mjs'], cwd=root, env=env)
    try:
        for _ in range(60):
            if process.poll() is not None:
                raise RuntimeError('No arrancó el servidor')
            try:
                with urlopen('http://127.0.0.1:3141/api/status', timeout=1) as response:
                    if response.read() == b'{"enabled":false}':
                        break
            except OSError:
                time.sleep(.05)
        else:
            raise RuntimeError('No se pudo iniciar Saldo sin clave')
        yield
    finally:
        process.terminate()
        process.wait()
