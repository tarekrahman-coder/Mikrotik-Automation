from netmiko import ConnectHandler
import os
import csv
from datetime import datetime

routers = [
    {
        "device_type": 'mikrotik_routeros',
        "host": "10.41.200.200",
        'username': 'eleven',
        'password': 'eveng-#2026',
        'port': 22
     },
      {
        "device_type": 'mikrotik_routeros',
        "host": "10.41.200.201",
        'username': 'eleven',
        'password': 'eveng-#2026',
        'port': 22
     },
      {
        "device_type": 'mikrotik_routeros',
        "host": "10.41.200.202",
        'username': 'eleven',
        'password': 'eveng-#2026',
        'port': 22
     },
      {
        "device_type": 'mikrotik_routeros',
        "host": "10.41.200.203",
        'username': 'eleven',
        'password': 'eveng-#2026',
        'port': 22
     }
]

def take_backup(router):

    try:
        print(f'Connecting to: {router['host']}')
        
        # configure
        net_connect = ConnectHandler(**router)
        result = net_connect.send_command('/export')

        # backup store
        today = datetime.now().strftime("%d-%m-%y")
        directory = os.path.join('Backups', today)

        if not os.path.exists(directory):
            os.makedirs(directory)
        
        filename = f"{router['host']}_config.rsc"
        full_path = os.path.join(directory, filename)

        with open(full_path, 'w') as eleven:
            eleven.write(result)

        
        print(f"Backup Success! Saved to {full_path}")


        # close the connection now
        net_connect.disconnect()



    except Exception as e:
        print(f"Faild to connection to {router['host']}. Getting error is {e}")




# with open('routers.csv', mode='r') as csv_file:
#     routers = csv.DictReader(csv_file)
#     for router in routers:
#         if 'port' in router:
#             router['port'] = int(router['port'])
#         take_backup(router)

for router in routers:
    take_backup(router)