#!/bin/bash
set -e
case $1 in
  build)
    docker-compose build
    ;;
  up)
    docker-compose up -d
    ;;
  down)
    docker-compose down
    ;;
  logs)
    if [ -z "$2" ]; then
      docker-compose logs -f
    else
      docker-compose logs -f $2
    fi
    ;;
  ingest)
    docker-compose run --rm backend python -m app.services.ingest
    ;;
  *)
    echo "Usage: ./docker.sh {build|up|down|logs [service]|ingest}"
    ;;
esac
