# Project 3: Secure Cloud Database

*Network security and defense in depth*

## Objective

Act as the cloud security engineer for a startup and place a database where the internet cannot reach it, encrypt it, and keep its password out of code.

![Architecture diagram: MySecureVPC with a public subnet, two private subnets, an encrypted RDS database and Parameter Store](./architecture.png)

## Approach and methodology

The design uses four independent layers, so that one mistake does not become a breach.

| Layer | Control |
|---|---|
| Network isolation | Private subnets whose route table has no path to the internet |
| Traffic filtering | A security group on the database and a network ACL on its subnets |
| Encryption at rest | RDS storage encrypted with an AWS KMS key |
| Protected credentials | Username and password held as encrypted SecureString values |

The password was generated at random, passed directly to the database and the encrypted store, and never displayed.

## Tools and technologies

Amazon VPC, route tables, security groups, network ACLs, RDS for PostgreSQL, AWS KMS, Systems Manager Parameter Store, AWS CLI, Lucidchart

## Challenges and resolutions

- **Two zones for one database.** The brief described one private subnet, but RDS requires two Availability Zones. A second private subnet was added.
- **A firewall with no memory.** Network ACLs do not remember earlier traffic, so replies needed their own outbound rule for ports 1024 to 65535.
- **Defaults that weaken the design.** A subnet group made by the console wizard would have included the public subnet. The group was created by hand first.

## Outcome

The route table is the proof of isolation. Its only route stays inside the network.

![Private route table with a single local route](./private-route-table.png)

The database answers only on port 5432 and only to the private subnets.

![Database security group rules](./database-security-group.png)

Encryption is enabled. It must be chosen when the database is created and cannot simply be switched on later.

![Database configuration showing encryption enabled](./encryption-at-rest.png)

## What I learned

"Public" and "private" are not labels. They are facts decided by a route table. I also learned to read a design for what it blocks by accident: under these rules a web server in the public subnet could not reach the database, so a production version would name the application's security group instead.

## Career alignment

My database coursework taught me to model data. This project taught me to protect it. Together they support the work I am aiming for, where data platforms must be both useful and secure.
