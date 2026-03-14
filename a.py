import json
import boto3
from time import gmtime, strftime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Laptoplistings')

def lambda_handler(event, context):
    now = strftime("%a, %d %b %Y %H:%M:%S +0000", gmtime())
    name = event['name'] 
    email = event['email'] 
    model = event['model'] 
    price = event['price'] 
    description = event['description'] 

    event['lastname'] + ' ' + event['phone_number']
    response = table.put_item(
        Item={
        'laptopId': now,  # Unique ID using current timestamp
        'name': name,
        'email': email,
        'model': model,
        'price': price,
        'description': description,
    })

    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda, ' + name)
    }

