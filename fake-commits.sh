#!/bin/bash

# Change this to the number of past days you want to backfill
DAYS=30

# Loop over each past day
for i in $(seq 1 $DAYS)
do
  export DATE=$(date -d "$i days ago" +"%Y-%m-%dT12:00:00")
  echo "Commit for $DATE"

  echo "$DATE" >> activity.log
  git add activity.log
  GIT_AUTHOR_DATE="$DATE" GIT_COMMITTER_DATE="$DATE" git commit -m "Backdated commit: $DATE"
done

git push origin main 