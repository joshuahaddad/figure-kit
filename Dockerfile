# Manim v0.19.0, the style's fonts (Euler maths via eulervm, CMU Serif text) and figkit.
# Build: docker build --network host -t figure-kit:<tag> <this repo or its git URL#tag>
# (--network host: the default build network could not reach the TeX mirror.)
FROM manimcommunity/manim:v0.19.0
USER root
# TeX Live 2024 is frozen, so tlmgr must use the historic repo.
RUN tlmgr option repository https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2024/tlnet-final \
 && tlmgr install eulervm \
 && apt-get update && apt-get install -y --no-install-recommends fonts-cmu && rm -rf /var/lib/apt/lists/* \
 && fc-cache -f
COPY figkit /opt/figure-kit/figkit
COPY bin /opt/figure-kit/bin
ENV PYTHONPATH=/opt/figure-kit/figkit PATH=/opt/figure-kit/bin:$PATH
USER manimuser
