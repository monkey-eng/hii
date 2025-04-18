import json

try: 
    with open("storebackend.json", "r") as f:
        products = json.load(f)
except FileNotFoundError:
    products = []
try: 
    with open("storebackend.json", "r") as f:
        cart = json.load(f)
except FileNotFoundError:
    cart = []
try: 
    with open("storebackend.json", "r") as f:
        user = json.load(f)
except FileNotFoundError:
    user = []
try: 
    with open("storebackend.json", "r") as f:
        orders = json.load(f)
except FileNotFoundError:
    orders = []

def (user_log):
    
