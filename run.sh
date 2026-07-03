#!/bin/bash
echo "=== Iniciando servidor ==="
echo ""
echo "========================================================"
echo "  API + Frontend: http://127.0.0.1:8000"
echo "  Documentación:  http://127.0.0.1:8000/docs"
echo "  Login:          http://127.0.0.1:8000/login.html"
echo "  Usuario:        admin"
echo "  Clave:          admin123"
echo "========================================================"
echo "  Presiona Ctrl+C para detener"
echo ""

python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
