#sudo mnt/vault/Projects/Scanner/venv/bin/python Scanner.py -t [IP+subnet]
import scapy.all as scapy
import optparse
import time
import os

def ret_arg():
    unpack = optparse.OptionParser()
    unpack.add_option("-t","--target", dest="target", help="Target IP/IP range")
    options, arguments = unpack.parse_args()
    return options

def scippy(ip):
    getarp = scapy.ARP(pdst=ip)
    bcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_req_bcast = bcast/getarp
    answered = scapy.srp(arp_req_bcast, timeout=3, verbose=False)[0]

    clist = []
    for clients in answered:
        cdict = {"ip": clients[1].psrc, "mac": clients[1].hwsrc}
        clist.append(cdict)
    return clist

def res_printer(res):
    print("IP\t\t\tMAC Address\n---------------------")
    for client in res:
        print(client["ip"] + "\t\t" +client["mac"])

def extract_mac(result):
    get_macs = set()
    for client in result:
        get_macs.add(client["mac"])

    return get_macs


opt = ret_arg()
result = scippy(opt.target)
old_macs = extract_mac(result)
seen_new_devices = set()

print("FIRST SCAN RESULTS:\n")
res_printer(result)

while True:
    print("\n===DELAY===")
    time.sleep(10)
    os.system("clear")
    print(f"All devices discovered:\n{seen_new_devices}")

    new_res = scippy(opt.target)
    new_macs = extract_mac(new_res)

    print("SECOND SCAN RESULTS:\n")
    res_printer(new_res)
    print("New device detected: ", new_macs - old_macs)
    new_devices = new_macs - old_macs
    seen_new_devices.update(new_devices)
    print("Detected: \n", seen_new_devices)
    old_macs = new_macs

