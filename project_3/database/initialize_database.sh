#!/bin/bash

# Drops and recreates the expenses database, user, tables and categories.
# I'm following the initialize_database.sh script from Professor Miller's clean_architecture example

# Create the logs folder if it doesn't exist yet
echo 'Creating logs directory if it does not already exist...'
mkdir -p logs
echo 'Deleting old log files if they exist...'
rm -f logs/*

d=$(date)
echo $d

# Create Database Version 1
echo "Running DB Version 1 Scripts..."
echo $d': Dropping database...' | tee -a logs/drop_database.log
mysql < db_version_1/drop_database.sql 2>&1 | tee -a logs/drop_database.log
echo $d': Dropping user...' | tee -a logs/drop_user.log
mysql < db_version_1/drop_user.sql 2>&1 | tee -a logs/drop_user.log
echo $d': Creating database...' | tee -a logs/create_database.log
mysql < db_version_1/create_database.sql 2>&1 | tee -a logs/create_database.log
echo $d': Creating user...' | tee -a logs/create_user.log
mysql < db_version_1/create_user.sql 2>&1 | tee -a logs/create_user.log
echo $d': Creating tables...' | tee -a logs/create_tables.log
mysql < db_version_1/create_tables.sql 2>&1 | tee -a logs/create_tables.log
echo $d': Inserting categories...' | tee -a logs/insert_categories.log
mysql < db_version_1/insert_categories.sql 2>&1 | tee -a logs/insert_categories.log