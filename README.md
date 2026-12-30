Task 2: VPC Network and Subnet Plan

Project Overview

This project contains a VPC network and subnet design for Jharokha Tickets Pvt Ltd.

The company plans to migrate its ticketing application from the Indore server room to AWS Cloud.

The objective is to design a secure and scalable network before creating cloud resources.

VPC Design

- VPC CIDR: 10.112.0.0/16
- Environment: Production
- Availability Zones: a, b, c
- Total Subnets: 9

Subnet Categories

1. Public Subnets: Used for load balancer nodes and NAT gateways.
2. App Subnets: Used for application containers.
3. Data Subnets: Used for databases, cache and search nodes.

IP Address Planning

All subnets have been allocated with 30% additional capacity.

AWS reserves 5 IP addresses in every subnet, so usable IP addresses have been calculated accordingly.

Network Security

- Public subnets can access the internet through an Internet Gateway.
- App subnets use NAT Gateways for required outbound internet access.
- Data subnets have no internet route.
- Security Groups control communication between application and database layers.

Validation

A Python script is included to validate:

- All subnets are inside the selected VPC.
- No proposed subnets overlap.
- No proposed subnet conflicts with existing networks.

Project Structure

- "data/" – Input CSV files.
- "calculations/" – Subnet calculations and planning.
- "scripts/" – Python validation script.
- "results/" – Final subnet allocation.
- "diagrams/" – Network architecture diagram.

Conclusion

The proposed network provides a scalable and secure foundation for migrating the production ticketing application to AWS.