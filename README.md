## Setup

Setup with by git clone + repository
Create an venv: python3 -m venv .venv
source .venv/bin/activate 
which python

Install dependencies and hide them: 
pip install python-dotenv
pip freeze > requirements.txt


## Run
python app/text_utils.py.


## Note
Copy information from the template .env.example but add your secrets and DO NOT commit/push your .env to git. ONLY commit/push on the .env.example 