#!/bin/bash
set -euxo pipefail


curl -fsSL https://get.docker.com | sh


useradd -m -s /bin/bash deploy
usermod -aG docker deploy


mkdir -p /home/deploy/.ssh /home/deploy/app


echo "${deploy_public_key}" > /home/deploy/.ssh/authorized_keys


chown -R deploy:deploy /home/deploy
chmod 700 /home/deploy/.ssh
chmod 600 /home/deploy/.ssh/authorized_keys
