from netmiko import ConnectHandler
import os
from datetime import datetime

private_key_v7 = os.path.expanduser(r"~\.ssh\id_rsa")
private_key_v6 = os.path.expanduser(r"~\.ssh\mikrotik_rsa")

routers = [
    {
        'device_type': 'mikrotik_routeros',
        'host': '10.41.200.200',
        'username': 'eleven',
        'use_keys': True,
        'key_file': private_key_v7
    },
    {
        'device_type': 'mikrotik_routeros',
        'host': '10.41.200.201',
        'username': 'eleven',
        'use_keys': True,
        'key_file': private_key_v6,
        'disabled_algorithms': {
        'pubkeys': ['rsa-sha2-256', 'rsa-sha2-512']
    }
    },
     {
        'device_type': 'mikrotik_routeros',
        'host': '10.41.200.202',
        'username': 'eleven',
        'use_keys': True,
        'key_file': private_key_v7
    },
    {
        'device_type': 'mikrotik_routeros',
        'host': '10.41.200.203',
        'username': 'eleven',
        'use_keys': True,
        'key_file': private_key_v6,
        'disabled_algorithms': {
        'pubkeys': ['rsa-sha2-256', 'rsa-sha2-512']
    }
      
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




for router in routers:
    take_backup(router)