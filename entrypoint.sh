#!/bin/bash
# Start Fail2Ban
fail2ban-server -b 2>/dev/null || true

# Start Asterisk in foreground
exec asterisk -fvvv
