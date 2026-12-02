@echo off
python ./lnwork/manage.py makemigrations

python ./lnwork/manage.py migrate
pause