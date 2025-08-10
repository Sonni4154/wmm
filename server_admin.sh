#!/bin/bash
set -e

APP_DIR="$(cd "$(dirname "$0")" && pwd)"
ENV_FILE="$APP_DIR/.env"
SERVICE="fastapi_app"
EMP_FILE="$APP_DIR/employees.txt"
DEPLOY_USER=${DEPLOY_USER:-deployuser}

[ -f "$EMP_FILE" ] || touch "$EMP_FILE"
[ -f "$ENV_FILE" ] && source "$ENV_FILE" || true

show_creds() {
    IP=$(curl -s ifconfig.me || echo "server-ip")
    DOMAIN_VAR=$(grep '^DOMAIN=' "$ENV_FILE" 2>/dev/null | cut -d= -f2)
    DB_URL=$(grep '^DATABASE_URL=' "$ENV_FILE" 2>/dev/null | cut -d= -f2)
    echo "Login -> admin / admin"
    echo "Website -> http://${DOMAIN_VAR:-$IP}:8000"
    echo "SSH user -> $DEPLOY_USER"
    echo "DB URL  -> ${DB_URL:-N/A}"
}

start_server() {
    systemctl start "$SERVICE" 2>/dev/null || "$APP_DIR/start_gui.sh" &
}

restart_server() {
    systemctl restart "$SERVICE" 2>/dev/null || { pkill -f uvicorn 2>/dev/null; "$APP_DIR/start_gui.sh" & }
}

reboot_box() {
    echo "Rebooting..."
    reboot
}

manage_cron() {
    while true; do
        echo "1) list jobs"; echo "2) add job"; echo "3) remove job"; echo "0) back";
        read -p "cron> " c
        case $c in
            1) crontab -l ;;
            2) read -p "enter cron line: " line; (crontab -l 2>/dev/null; echo "$line") | crontab - ;;
            3) crontab -l | nl -ba; read -p "number to delete: " n; crontab -l | sed "${n}d" | crontab - ;;
            0) break ;;
        esac
    done
}

test_integrations() {
    python3 - <<'PY'
from qb_clients import sync_all
from database import SessionLocal
try:
    db=SessionLocal(); sync_all(db); print('QuickBooks OK')
finally:
    db.close()
PY
}

view_logs() {
    tail -n 50 "$APP_DIR"/*.log 2>/dev/null || echo "No logs yet"
}

add_employee() {
    read -p "Employee name: " name
    echo "$name" >> "$EMP_FILE"
}

remove_employee() {
    nl -ba "$EMP_FILE"; read -p "number to remove: " n; sed -i "${n}d" "$EMP_FILE"
}

edit_env() {
    ${EDITOR:-nano} "$ENV_FILE"
}

view_env() {
    cat "$ENV_FILE"
}

while true; do
    echo "--- Admin Menu ---"
    echo "1) start server"
    echo "2) restart server"
    echo "3) display credentials"
    echo "4) reboot server"
    echo "5) cron jobs"
    echo "6) test integrations"
    echo "7) view logs"
    echo "8) add employee"
    echo "9) remove employee"
    echo "10) edit .env"
    echo "11) view .env"
    echo "0) quit"
    read -p "> " choice
    case $choice in
        1) start_server ;;
        2) restart_server ;;
        3) show_creds ;;
        4) reboot_box ;;
        5) manage_cron ;;
        6) test_integrations ;;
        7) view_logs ;;
        8) add_employee ;;
        9) remove_employee ;;
        10) edit_env ;;
        11) view_env ;;
        0) exit 0 ;;
    esac
    echo ""
done
