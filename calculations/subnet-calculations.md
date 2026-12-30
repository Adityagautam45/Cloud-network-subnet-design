Task 2: VPC Network and Subnet Plan

1. Project Overview

Company: Jharokha Tickets Pvt Ltd

Objective: Design a VPC network and subnet plan for migrating the production ticket application to the cloud.

VPC CIDR Block: 10.112.0.0/16

Environment: Production

Availability Zones: A, B and C

Total Subnets: 9

2. CIDR Calculation

Formula:

Total IP Addresses = 2^(32 - Prefix Length)

Usable IP Addresses = Total IP Addresses - 5

CIDR| Total IPs| Usable IPs
/24| 256| 251
/26| 64| 59
/22| 1024| 1019
/27| 32| 27

3. Public Subnet Calculation

Peak Hosts = 40

30% Extra Capacity = 40 × 0.30 = 12

Required Hosts = 40 + 12 = 52

Selected CIDR = /26

Usable IPs = 59

4. Application Subnet Calculation

Peak Hosts = 410

30% Extra Capacity = 410 × 0.30 = 123

Required Hosts = 410 + 123 = 533

Selected CIDR = /22

Usable IPs = 1019

5. Data Subnet Calculation

Peak Hosts = 18

30% Extra Capacity = 18 × 0.30 = 5.4

Required Hosts = 24 (rounded up)

Selected CIDR = /27

Usable IPs = 27

6. Final Subnet Allocation

Subnet| Availability Zone| CIDR| Required Hosts| Usable IPs
Public| A| 10.112.12.0/26| 52| 59
Public| B| 10.112.12.64/26| 52| 59
Public| C| 10.112.12.128/26| 52| 59
App| A| 10.112.0.0/22| 533| 1019
App| B| 10.112.4.0/22| 533| 1019
App| C| 10.112.8.0/22| 533| 1019
Data| A| 10.112.12.192/27| 24| 27
Data| B| 10.112.12.224/27| 24| 27
Data| C| 10.112.13.0/27| 24| 27

7. Network Security

- Public subnets use an Internet Gateway.
- Application subnets use NAT Gateway for outbound internet access.
- Data subnets have no internet route.
- Internal application-to-data traffic is allowed through controlled security rules.

8. Conclusion

The proposed VPC network provides sufficient IP capacity, avoids overlapping network ranges and separates public, application and database workloads for better network security.