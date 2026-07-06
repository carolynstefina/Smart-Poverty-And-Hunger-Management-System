"""
manage.py  –  Development server entry point.
Usage: python manage.py [--port 8000] [--host 0.0.0.0]
"""
import argparse, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from poverty_checker.settings import create_app

def main():
    parser = argparse.ArgumentParser(description="Poverty System dev server")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--no-debug", action="store_true")
    args = parser.parse_args()
    create_app().run(debug=not args.no_debug, host=args.host, port=args.port)

if __name__ == "__main__":
    main()
