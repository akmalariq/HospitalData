import os
import subprocess
import pandas as pd
import psycopg2

# install postgresql
print("Installing PostgreSQL ... ")
subprocess.run("sudo apt-get update", shell=True, check=True)
subprocess.run("sudo apt-get install -y postgresql postgresql-contrib", shell=True, check=True)

# start postgresql
print("Starting PostgreSQL ... ")
subprocess.run("sudo service postgresql start", shell=True, check=True)

# create database and user
print("Creating Database and User ... ")
subprocess.run("sudo -u postgresql psql -c \"CREATE DATABASE hospital_db;\"", shell=True)
subprocess.run("sudo -u postgresql psql -c \"CREATE USER usr WITH PASSWORD 'password_punya_user1';\"", shell=True)
subprocess.run("sudo -u postgresql psql -c \"GRANT ALL PROVILEGES ON DATABASE hospital_db TO usr';\"", shell=True)

# connect to db and create table from csv
print("Loading CSV into PostgreSQL ... ")
hospital_general_info_df = pd.read_csv("hospital_general_info.csv")

# connect to 
