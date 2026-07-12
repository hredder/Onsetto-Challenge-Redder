import onsetto_client
from onsetto_client import OnsettoClient  # Adjust import based on your file structure

client = OnsettoClient("candidate1@onsetto.test", "Password123!")
#good
#print(client.get_me())
#print(client.get_listings())
#print(client.get_orders())
print(client.update_banking("021000021", "26207729"))
print(client.update_payment("Test User", "4242424242424242", 12, 2027, "123"))

#not good
#print(client.create_order(uuid="e2737123"))

