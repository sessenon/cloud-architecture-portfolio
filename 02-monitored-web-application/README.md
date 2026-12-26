# Project 2: Monitored Web Application

*Five AWS services working as one system, watched and load tested*

## Objective

Build a small web application that shows a picture from object storage and rows from a private database, then prove that someone is alerted when the server is under pressure.

![Architecture diagram: visitors reach EC2 through an internet gateway; RDS sits in a private subnet; CloudWatch and SNS send alerts](./architecture.png)

## Approach and methodology

| Service | Job in the system |
|---|---|
| Amazon VPC | A private network with one public and two private subnets |
| Amazon EC2 | The web server, running Apache on Amazon Linux 2023 |
| Amazon S3 | Stores the picture, with all public access blocked |
| Amazon RDS | PostgreSQL database with no public address |
| Amazon CloudWatch | One dashboard and two alarms, with email through SNS |

Access follows least privilege. The server uses an IAM role that can read one bucket and one encrypted password, so no keys are stored on it. The database accepts connections only from the web server's security group.

![The finished page: a picture from S3 and a table from RDS](./web-page.png)

## Tools and technologies

Amazon VPC, EC2, S3, RDS for PostgreSQL, IAM, Systems Manager Parameter Store, CloudWatch, SNS, AWS CLI, Bash, SQL, Lucidchart

## Challenges and resolutions

- **The database refused the first network design.** RDS needs subnets in two Availability Zones, even for a single database. A third subnet solved it.
- **One busy process showed only 50% CPU.** The server has two virtual processors and the metric is their average. The load test needed two processes to pass the 70% limit.
- **Browser based SSH was blocked.** The terminal connects from an AWS address range, so the firewall rule had to name that range as well as my own address.

## Outcome

**Access was tested by trying to break the rules.** The server could list its picture, but an upload and a request to list all buckets were both refused.

![Terminal showing two AccessDenied errors](./s3-write-denied.png)

**The database connection is encrypted.** A query from the server returned the sample rows over TLS 1.3.

![Query result and TLS check](./database-query-tls.png)

**The alarm was made to fire.**

| Time (UTC) | What happened |
|---|---|
| 10:49:59 | One processor busy, about 50%: alarm stays OK |
| 10:53:59 | Both processors busy, about 100% |
| 10:58:53 | Alarm fires and the email is sent |
| 11:01:59 | Load stops |
| 11:04:53 | Alarm returns to OK |

![Dashboard during the load test](./dashboard-during-test.png)

![The alert email](./alarm-email.png)

**Not production ready.** The page uses plain HTTP and there is only one server and one database. HTTPS, a load balancer, a second server and a Multi-AZ database come next.

## What I learned

Services are easy to create one at a time. The engineering is in the connections between them: who may talk to whom, with what permission, and who hears about it when something fails.

## Career alignment

A cloud engineer has to run a whole system, not a single service. This project joins networking, databases, security and monitoring, which are the areas I already work across at WE-CARE Foundation.
