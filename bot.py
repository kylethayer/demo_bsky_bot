# Load some code called "Client" from the "atproto" library that will help us work with Bluesky
from atproto import Client

# Login to Bluesky
from bluesky_keys import handle, password

client = Client(base_url="https://bsky.social")
client.login(handle, password)

# Send a Bluesky post
# TODO: modify the text in the quotes below to change what this bot posts to Bluesky:
client.send_post("This is a test post made using a github action!")
