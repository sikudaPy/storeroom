#!/bin/bash
PIDFILE=~/celery.pid
if [ ! -f "$PIDFILE" ] || ! kill -0 $(cat "$PIDFILE") 2>/dev/null; then
    cd ~/your_site/public_html
    ~/your_venv/bin/celery -A your_project worker --loglevel=INFO --concurrency=1 --detach --pidfile=$PIDFILE --logfile=~/celery.log
fi

# • Make it executable (chmod +x ~/start_celery.sh) and schedule it in the Cron section of the Beget panel to run every 5 minutes (*/5 * * * * ~/start_celery.sh).
# • Note: Keep --concurrency=1 or 2 on shared hosting to avoid hitting Beget's CPU/RAM limits (CP limits), which will cause the host to kill your worker processes.