from netmiko import ConnectHandler

Cisco_Device = {
    "device_type" : "cisco_ios",
    "host" : "sandbox-iosxr-1.cisco.com",
    "username" : "admin",
    "password" : "C1sco12345"
   
}

connection = ConnectHandler(**Cisco_Device)
output = connection.send_command("show ip int brief")
print(output)
connection.disconnect()