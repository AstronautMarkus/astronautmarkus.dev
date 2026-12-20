#!/usr/bin/env python3
"""Run the Flask backend and the Vite frontend together for development.

    python dev.py                 # both: Flask on :5001, Vite on :5173 (open this one), on every interface
    python dev.py --host 127.0.0.1  # only reachable from this machine
    python dev.py --only back     # just Flask
    python dev.py --only front    # just Vite
    python dev.py --install       # npm install first (also done automatically if node_modules is missing)

Each server's output is prefixed and colored. Ctrl+C stops both; if one of
them dies, the other is stopped too. Vite proxies /api, /media, /static... to
Flask (frontend/vite.config.ts), so the browser only ever talks to :5173.

By default both listen on 0.0.0.0, so phones and other machines on the LAN can
open the site too. Flask runs in debug mode: use this on trusted networks only.
"""
import argparse
import os
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / 'backend'
FRONTEND = ROOT / 'frontend'

COLORS = {'flask': '\033[32m', 'vite': '\033[36m', 'dev': '\033[35m'}
RESET = '\033[0m'
USE_COLOR = sys.stdout.isatty() and os.environ.get('NO_COLOR') is None

print_lock = threading.Lock()


def log(name: str, line: str) -> None:
    tag = f'[{name}]'.ljust(8)
    if USE_COLOR:
        tag = f'{COLORS.get(name, "")}{tag}{RESET}'
    with print_lock:
        print(f'{tag}{line}', flush=True)


def find_python() -> str:
    """The project venv's Python (repo root .venv, then backend/.venv), else this interpreter."""
    bin_dir = 'Scripts' if os.name == 'nt' else 'bin'
    exe = 'python.exe' if os.name == 'nt' else 'python'
    for venv in (ROOT / '.venv', BACKEND / '.venv'):
        candidate = venv / bin_dir / exe
        if candidate.exists():
            # don't resolve(): following the venv's symlink would drop its site-packages
            return str(candidate)
    return sys.executable


WILDCARD_HOSTS = ('0.0.0.0', '::', '')


def lan_ip() -> str | None:
    """This machine's address on the local network: the source address the OS would
    pick for an outside route. A UDP connect sends no packet, it only picks the route."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('10.255.255.255', 1))
            ip = s.getsockname()[0]
    except OSError:
        return None
    return None if ip.startswith('127.') else ip


def find_npm() -> str:
    npm = shutil.which('npm')
    if not npm:
        sys.exit('npm not found: install Node.js (https://nodejs.org) to run the frontend.')
    return npm


def stream(name: str, proc: subprocess.Popen) -> None:
    assert proc.stdout is not None
    for raw in proc.stdout:
        log(name, raw.rstrip('\n'))


def start(name: str, cmd: list[str], cwd: Path, env: dict[str, str]) -> subprocess.Popen:
    log('dev', f'starting {name}: {" ".join(cmd)}  (in {cwd.relative_to(ROOT)}/)')
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        # own process group, so stopping it also stops the children it spawns
        start_new_session=os.name != 'nt',
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == 'nt' else 0,
    )
    threading.Thread(target=stream, args=(name, proc), daemon=True).start()
    return proc


def stop(name: str, proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    log('dev', f'stopping {name}…')
    try:
        if os.name == 'nt':
            proc.send_signal(signal.CTRL_BREAK_EVENT)
        else:
            os.killpg(proc.pid, signal.SIGTERM)
        proc.wait(timeout=8)
    except (ProcessLookupError, subprocess.TimeoutExpired):
        if os.name == 'nt':
            proc.kill()
        else:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


def _interrupt(signum, _frame) -> None:
    raise KeyboardInterrupt


def install_signal_handlers() -> None:
    """Shut down cleanly on Ctrl+C, kill/systemd (SIGTERM) or a closed terminal (SIGHUP).

    Set explicitly: a shell starts background jobs with SIGINT ignored, and
    SIGTERM would otherwise end this script without stopping the servers.
    """
    for name in ('SIGINT', 'SIGTERM', 'SIGHUP'):
        sig = getattr(signal, name, None)
        if sig is not None:
            signal.signal(sig, _interrupt)


def main() -> int:
    install_signal_handlers()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--only', choices=('back', 'front'), help='run just one side')
    parser.add_argument('--host', default='0.0.0.0',
                        help='host for both servers (default 0.0.0.0: every interface, LAN included)')
    parser.add_argument('--backend-port', type=int, default=5001)
    parser.add_argument('--frontend-port', type=int, default=5173)
    parser.add_argument('--install', action='store_true', help='run npm install before starting')
    args = parser.parse_args()

    # where to reach a server from this machine: a wildcard bind address is not one
    local_host = '127.0.0.1' if args.host in WILDCARD_HOSTS else args.host

    run_back = args.only in (None, 'back')
    run_front = args.only in (None, 'front')

    env = {**os.environ, 'PYTHONUNBUFFERED': '1', 'FORCE_COLOR': '1'}
    procs: dict[str, subprocess.Popen] = {}

    if run_front:
        npm = find_npm()
        if args.install or not (FRONTEND / 'node_modules').exists():
            log('dev', 'npm install…')
            if subprocess.run([npm, 'install'], cwd=FRONTEND).returncode != 0:
                log('dev', 'npm install failed')
                return 1

    try:
        if run_back:
            procs['flask'] = start(
                'flask',
                [find_python(), 'main.py', '--host', args.host, '--port', str(args.backend_port)],
                BACKEND,
                env,
            )
        if run_front:
            front_env = {
                **env,
                'BACKEND_URL': f'http://{local_host}:{args.backend_port}',
                'FRONTEND_PORT': str(args.frontend_port),
            }
            procs['vite'] = start('vite', [npm, 'run', 'dev', '--', '--host', args.host], FRONTEND, front_env)

        port = args.frontend_port if run_front else args.backend_port
        log('dev', f'open http://{local_host}:{port}  (Ctrl+C stops everything)')
        if args.host in WILDCARD_HOSTS:
            ip = lan_ip()
            if ip:
                log('dev', f'on your network: http://{ip}:{port}')

        while True:
            for name, proc in procs.items():
                code = proc.poll()
                if code is not None:
                    log('dev', f'{name} exited with code {code}; shutting down the rest')
                    return code or 1
            time.sleep(0.5)
    except KeyboardInterrupt:
        with print_lock:
            print(flush=True)
        return 0
    finally:
        for name, proc in procs.items():
            stop(name, proc)


if __name__ == '__main__':
    sys.exit(main())
