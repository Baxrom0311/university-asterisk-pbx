FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    asterisk \
    asterisk-core-sounds-en \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

EXPOSE 5060/udp 5060/tcp 10000-10050/udp

CMD ["asterisk", "-fvvv"]
