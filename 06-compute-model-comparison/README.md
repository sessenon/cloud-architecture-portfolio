# Project 6: Comparing Three Ways to Run Code

*Virtual servers, Auto Scaling and serverless functions*

## Objective

Decide when to use a single server, a group of servers that manages itself, or a serverless function, based on observed behavior.

![Architecture of the EC2, Auto Scaling and Lambda build](./architecture.png)

## Approach and methodology

The same account and Region hosted one EC2 server, one Auto Scaling group and one Lambda function. Each was started, tested and, for the group, deliberately broken.

| | EC2 | EC2 Auto Scaling | AWS Lambda |
|---|---|---|---|
| I manage | System, patches, capacity, recovery | A template and size limits | Code and settings |
| Observed speed | About 1 minute to start | 9 seconds to add a server | 235 ms first run, about 2 ms after |
| When it fails | Stays down until someone acts | Replaced automatically | AWS runs it in a new environment |
| I pay for | Every running second | The same rate, for running servers | Requests and run time |
| Best fit | Admin tools, older software | A catalog website at launch time | Order emails, image resizing |

## Tools and technologies

Amazon EC2, EC2 Instance Connect, EC2 Auto Scaling, launch templates, AWS Lambda (Python), CloudWatch Logs, Linux, Lucidchart

## Challenges and resolutions

- **No key file to protect.** EC2 Instance Connect issues a temporary key for each session, so there was no private key to store or lose.
- **Cold starts have a price.** AWS now bills the startup time of a function. The first run was billed at 238 ms and the next at 2 ms.

## Outcome

One server in the group was terminated by hand. The group marked it unhealthy and began a replacement about one second later, without any action from me.

![Auto Scaling activity history: scale out, failure and replacement](./scaling-activity.png)

## What I learned

There is no single best compute service. The right question is how much control the workload needs, and how much responsibility the team can carry.

## Career alignment

Small organizations cannot afford to run every workload the most expensive way. Matching the service to the job is a decision I expect to make often as a cloud engineer.
