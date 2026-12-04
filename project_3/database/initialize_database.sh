#!/bin/bash

set -e
set -o pipefail

mkdir -p logs

echo "Deleting the expenses database and its saved records..."
mysql < database/drop_database.sql 2>&1 | tee -a logs/drop_database.log

echo "Creating the expenses database and adding the default categories..."
mysql < database/schema.sql 2>&1 | tee -a logs/create_database.log