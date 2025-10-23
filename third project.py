from netmiko import ConnectHandler 
Cisco_Device = {
    "device_type" : "cisco_ios",
    "host" : "192.168.31.52",
    "username" : "cisco",
    "password" : "123456789"
}
Connection = ConnectHandler(**Cisco_Device)
which_prompt = Connection.find_prompt()
print(which_prompt)
Connection.config_mode()
Output = Connection.send_command("hostname My_Router", expect_string="")
print(Output)
Connection.disconnect()