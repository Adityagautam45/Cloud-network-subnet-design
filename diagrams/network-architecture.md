# AWS VPC Network Architecture

```text
                  INTERNET
                      |
                      |
              Internet Gateway
                      |
          AWS VPC: 10.112.0.0/16
                      |
       --------------------------------
       |              |               |
    AZ-a             AZ-b            AZ-c
       |              |               |
  PUBLIC SUBNET   PUBLIC SUBNET   PUBLIC SUBNET
  10.112.12.0/26  10.112.12.64/26 10.112.12.128/26
       |              |               |
       --------------------------------
                      |
                 APP SUBNETS
                      |
       --------------------------------
       |              |               |
    AZ-a             AZ-b            AZ-c
       |              |               |
  10.112.0.0/22  10.112.4.0/22  10.112.8.0/22
       |              |               |
       --------------------------------
                      |
                 DATA SUBNETS
                      |
       --------------------------------
       |              |               |
    AZ-a             AZ-b            AZ-c
       |              |               |
 10.112.12.192/27 10.112.12.224/27 10.112.13.0/27

       DATA SUBNETS HAVE NO INTERNET ROUTE
```