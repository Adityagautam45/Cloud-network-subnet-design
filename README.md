Task 2: VPC Network and Subnet Plan

Project Overview

This project contains a VPC network and subnet design for Jharokha Tickets Pvt Ltd.

The company plans to migrate its ticketing application from the Indore server room to AWS Cloud.

VPC Design

- VPC CIDR: 10.112.0.0/16
- Environment: Production
- Availability Zones: a, b, c
- Total Subnets: 9

Subnet Categories

1. Public Subnets: Load balancer nodes and NAT gateways.
2. App Subnets: Application containers.
3. Data Subnets: Database, cache and search nodes.

IP Address Planning

All subnets include 30% additional capacity. AWS reserves 5 IP addresses in every subnet.

Network Security

- Public subnets use an Internet Gateway.
- App subnets use NAT Gateways for required outbound internet access.
- Data subnets have no internet route.
- Security Groups control communication between application and database layers.

Validation

The Python script checks:

- All subnets are inside the selected VPC.
- No proposed subnets overlap.
- No conflicts exist with existing networks.

Project Structure

- data/ – Input CSV files.
- calculations/ – Subnet calculations.
- scripts/ – Python validation script.
- results/ – Final subnet allocation.
- diagrams/ – Network architecture diagram.

Conclusion

The proposed network provides a scalable and secure foundation for migrating the production ticketing application to AWS.