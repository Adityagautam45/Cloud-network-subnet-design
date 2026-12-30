import ipaddress

# Main VPC network
vpc = ipaddress.ip_network("10.112.0.0/16")

# Proposed 9 subnets
subnets = [
    "10.112.12.0/26",
    "10.112.12.64/26",
    "10.112.12.128/26",
    "10.112.0.0/22",
    "10.112.4.0/22",
    "10.112.8.0/22",
    "10.112.12.192/27",
    "10.112.12.224/27",
    "10.112.13.0/27"
]

# Existing networks
existing = [
    "10.0.0.0/16",
    "10.8.0.0/22",
    "10.12.0.0/14",
    "10.20.0.0/22",
    "10.32.0.0/20",
    "10.36.0.0/16",
    "10.50.0.0/21",
    "10.64.0.0/12",
    "10.100.0.0/14",
    "10.104.0.0/13",
    "172.16.0.0/20",
    "172.17.0.0/16",
    "172.31.0.0/16",
    "192.168.0.0/16"
]

networks = [ipaddress.ip_network(s) for s in subnets]
old_networks = [ipaddress.ip_network(s) for s in existing]

print("Starting VPC subnet validation...")

# Check subnet inside VPC
for net in networks:
    if not net.subnet_of(vpc):
        print("ERROR: Subnet outside VPC:", net)
        raise SystemExit(1)

# Check subnet overlap
for i in range(len(networks)):
    for j in range(i + 1, len(networks)):
        if networks[i].overlaps(networks[j]):
            print("ERROR: Subnet overlap:", networks[i], networks[j])
            raise SystemExit(1)

# Check existing network conflicts
for net in networks:
    for old in old_networks:
        if net.overlaps(old):
            print("ERROR: Existing network conflict:", net, old)
            raise SystemExit(1)

print("SUCCESS: All 9 subnets are inside the VPC.")
print("SUCCESS: No subnet overlaps another subnet.")
print("SUCCESS: No existing network conflicts found.")
print("VPC subnet validation completed successfully!")