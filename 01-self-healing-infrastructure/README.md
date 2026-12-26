# Project 1: Self Healing Infrastructure with Failure Alerts

*Infrastructure as code, automation and event driven design*

## Objective

If WE-CARE Publishing's web server failed at 2 a.m., a new one should start by itself, and someone should be told. The project had two halves: describe the servers as code so that they repair themselves, and build a separate alert chain that reports every termination by email.

![Architecture diagram: an Auto Scaling group deployed by CloudFormation, with an alert chain through EventBridge, Lambda, CloudWatch and SNS](./architecture.png)

## Approach and methodology

A CloudFormation template defines a security group, a launch template and an Auto Scaling group that spans two Availability Zones. Separately, an EventBridge rule listens for terminated instances and invokes a Lambda function. The function writes one line to CloudWatch Logs, a metric filter counts that line, and an alarm sends an email through SNS. The two halves are independent, so a fault in one does not silence the other.

| Setting | Template supplied | Template deployed | Reason |
|---|---|---|---|
| Machine image | Fixed image ID | Parameter that finds the latest image | Image IDs belong to one Region |
| Instance type | t2.micro | t3.micro | Stockholm has no t2 instances |
| Security group | By name | By ID | Names cannot be combined with subnets |
| SSH access | Open to the internet | Removed | No key pair was used, so it was only a risk |
| Subnets | One | Two, in two zones | Survives the loss of a zone |
| Metadata service | Not set | IMDSv2 required | Blocks requests without a token |

The core of the function is deliberately small:

```python
def lambda_handler(event, context):
    detail = event.get("detail", {})
    instance_id = detail.get("instance-id", "unknown")
    state = detail.get("state", "unknown")
    message = f"EC2 Instance {instance_id} has been {state}."
    print(message)  # goes to CloudWatch Logs
    return {"statusCode": 200, "body": json.dumps(message)}
```

**Source files:** [asg-template.yaml](./asg-template.yaml) · [lambda_function.py](./lambda_function.py) · [event-pattern.json](./event-pattern.json)

## Tools and technologies

AWS CloudFormation, EC2 Auto Scaling, EventBridge, Lambda (Python 3.14), CloudWatch Logs and alarms, SNS, CloudTrail, Lucidchart

## Challenges and resolutions

**An alarm that could never sound.** The supplied filter searched the log for "EC2 Instance Terminate". The function writes "has been terminated", and filter patterns match exact terms. Tested against real log data, the original pattern found 0 of 5 events and the corrected pattern found the 1 that mattered.

![Filter test with the original pattern: no matches](./filter-original-0-matches.png)

![Filter test with the corrected pattern: one match](./filter-corrected-1-match.png)

**Permissions that were far too wide.** The console created a role with access to nearly every AWS service, only to start one function. It was replaced with a resource policy that lets a single rule invoke a single function.

## Outcome

The stack deployed in 33 seconds. The test was to terminate the running server and touch nothing else.

| Event | Time after termination |
|---|---|
| Failure recorded in the log | 17 seconds |
| Alarm raised and email sent | 61 seconds |
| Replacement server launched | 72 seconds |

![Auto Scaling activity history showing the failed instance removed and a replacement launched](./self-healing-activity.png)

![Alarm history showing the change to In alarm and the email action](./alarm-history.png)

**Known gap.** The Lambda function ran under an existing role that was broader than it needed. A role that can only write logs is the first improvement I would make.

## What I learned

A silent alarm and a healthy system look the same. An alert is finished only after it has been triggered on purpose.

## Career alignment

This is the project closest to the work I want to do: infrastructure that is written down, repairs itself and reports honestly. It extends my automation background from business processes to the platform that runs them.
