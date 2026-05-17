# Shop GraphQL API

## Features
- Create Shop
- Update Shop
- Delete Shop
- Fetch All Shops
- Fetch Shop By ID

## Technologies
- Python
- Django
- Graphene-Django
- SQLite

## Run Project

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py runserver

## GraphQL Endpoint

http://127.0.0.1:8000/graphql/

## Sample Query

query {
  allShops {
    id
    name
    email
    phone
    address
  }
}