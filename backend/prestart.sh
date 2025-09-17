#!/bin/sh

apt-get update
apt-get install -y wkhtmltopdf fonts-freefont-ttf
apt-get install -y libsmbclient-dev libsmbclient
pip install -r /app/requirements.txt
