#!/bin/bash
# Convert and merge the given years, one after the other. It starts again where it stopped.
# A year that fails keeps its tiles, and the next year continues.
rm -rf /work/*
for year in "$@"; do
  folder=/data/out/year=$year
  if [ -e "$folder/merged.json" ]; then echo "$year: already merged"; continue; fi
  echo "== $year $(date -u +%FT%TZ)"
  rm -f "$folder/merged.part.copc.laz"
  /v/bin/python -u /code/convert.py "$year" --heads /data/heads.json --out /data/out || \
    /v/bin/python -u /code/convert.py "$year" --heads /data/heads.json --out /data/out || { echo "FAIL convert $year"; continue; }
  case $year in 2018|2022|2025) options="--block-level 7 --jobs 2" ;; *) options="" ;; esac
  # merge.py compares all points of the finished file with the tiles. Only then the tiles go.
  if /v/bin/python -u /code/merge.py "$year" --out /data/out $options && [ -e "$folder/merged.json" ]; then
    find "$folder" -name "*.copc.laz" ! -name "merged.copc.laz" -delete
    echo "OK $year $(date -u +%FT%TZ)"
  else
    echo "FAIL merge $year"
  fi
done
echo "queue done $(date -u +%FT%TZ)"
sleep infinity  # Docker starts a container again after a reboot, but also after its script ends
