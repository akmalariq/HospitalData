import os
import subprocess
import pandas as pd
import psycopg2

# Install postgresql
print("Installing Postgresql ... ")
subprocess.run("sudo apt-get update", shell=True, check=True)
subprocess.run("sudo apt-get install -y postgresql postgresql-contrib", shell=True, check=True)

# start