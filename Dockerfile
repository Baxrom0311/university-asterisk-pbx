FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    asterisk \
    asterisk-core-sounds-en \
    fail2ban \
    iptables \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Fail2Ban config for Asterisk
RUN mkdir -p /etc/fail2ban/filter.d
COPY security/jail.local /etc/fail2ban/jail.local
COPY security/asterisk.conf /etc/fail2ban/filter.d/asterisk.conf

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 5060/udp 5060/tcp 10000-10050/udp

CMD ["/entrypoint.sh"]
