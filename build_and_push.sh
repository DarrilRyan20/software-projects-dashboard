#!/usr/bin/env bash
set -euo pipefail

# ----------------------------------------------------------------------
# Environment variables
# ----------------------------------------------------------------------
DOCKER_USER="4tech_cameroun"
IMAGE_NAME="hca2026"
VERSION_TAG="V1"

FULL_IMAGE="${DOCKER_USER}/${IMAGE_NAME}:${VERSION_TAG}"

echo "Building image: ${FULL_IMAGE}"
docker build -t "${FULL_IMAGE}" .

echo "Pushing image: ${FULL_IMAGE}"
docker push "${FULL_IMAGE}"

echo "Pipeline complete: ${FULL_IMAGE}"
