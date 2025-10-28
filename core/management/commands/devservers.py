import os
import subprocess
import time
import signal
import sys
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = 'Start both Django and Vite development servers'

    def add_arguments(self, parser):
        parser.add_argument(
            '--django-port',
            type=int,
            default=8000,
            help='Django development server port (default: 8000)'
        )
        parser.add_argument(
            '--vite-port',
            type=int,
            default=5173,
            help='Vite development server port (default: 5173)'
        )
        parser.add_argument(
            '--host',
            type=str,
            default='127.0.0.1',
            help='Host to bind servers to (default: 127.0.0.1)'
        )

    def handle(self, *args, **options):
        django_port = options['django_port']
        vite_port = options['vite_port']
        host = options['host']

        self.stdout.write(self.style.SUCCESS('🚀 Starting Django Vite development servers...'))
        
        # Start Vite dev server
        vite_process = subprocess.Popen(
            ['npm', 'run', 'dev'],
            cwd='frontend',
            env={**os.environ, 'PORT': str(vite_port)},
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        # Wait a moment for Vite to start
        time.sleep(3)

        # Start Django dev server
        django_process = subprocess.Popen([
            sys.executable, 'manage.py', 'runserver', 
            f'{host}:{django_port}'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        self.stdout.write(
            self.style.SUCCESS(
                f'✅ Servers started:\n'
                f'   Django: http://{host}:{django_port}\n'
                f'   Vite:   http://{host}:{vite_port}\n'
                f'   Press Ctrl+C to stop both servers'
            )
        )

        try:
            # Wait for either process to finish
            while True:
                time.sleep(1)
                if vite_process.poll() is not None:
                    self.stdout.write(
                        self.style.ERROR('Vite server stopped unexpectedly')
                    )
                    break
                if django_process.poll() is not None:
                    self.stdout.write(
                        self.style.ERROR('Django server stopped unexpectedly')
                    )
                    break
        except KeyboardInterrupt:
            self.stdout.write(self.style.WARNING('\n🛑 Stopping servers...'))
            
            # Terminate both processes
            vite_process.terminate()
            django_process.terminate()
            
            # Wait for processes to terminate
            try:
                vite_process.wait(timeout=5)
                django_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                # Force kill if they don't terminate gracefully
                vite_process.kill()
                django_process.kill()
            
            self.stdout.write(self.style.SUCCESS('✅ All servers stopped'))