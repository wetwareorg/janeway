# The default container universe for a check: no network, read-only /src, non-root.
FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 python3-numpy nodejs gcc g++ make coreutils ca-certificates \
    && rm -rf /var/lib/apt/lists/*
ENV PYTHONDONTWRITEBYTECODE=1 HOME=/tmp JANEWAY_SRC=/src
WORKDIR /tmp
