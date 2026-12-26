# Cloud Architecture Portfolio

**Turvon Al Weah** · Cloud, Automation & Data Engineer
M.S. Computer Science (in progress), Concordia University, St. Paul

---

## Introduction

This portfolio collects my work from CST 540, Cloud Architecture and Infrastructure, a graduate course at Concordia University, St. Paul, completed between November and December 2026. Its purpose is to show what I can design, how I test it, and how I make decisions when a system has to be secure, affordable and able to fail safely.

I am building toward a role as a cloud and automation engineer with a strong foundation in data. For about ten years I have managed networks, servers and technology systems for a nonprofit in Liberia. My earlier graduate work covered [database engineering](https://github.com/sessenon/database-engineering-portfolio) and [process automation](https://github.com/sessenon/automation-engineering-portfolio). This course added the platform underneath both.

The projects are laboratory builds in an AWS free plan account in the Stockholm Region. WE-CARE Publishing, where I work, appears as a scenario. None of these systems runs in production there. Account numbers in the screenshots are masked.

---

## Projects

Ordered by relevance to my target role.

| # | Project | What it demonstrates | Result |
|---|---|---|---|
| 1 | [Self healing infrastructure with failure alerts](./01-self-healing-infrastructure) | Infrastructure as code, event driven automation | Failed server replaced in 72 seconds, alert sent in 61 |
| 2 | [Monitored web application](./02-monitored-web-application) | System integration, monitoring, least privilege | Alarm proven with a load test |
| 3 | [Secure cloud database](./03-secure-cloud-database) | Network security, encryption | Four independent layers of protection |
| 4 | [Photo storage layer](./04-photo-storage-layer) | Storage design, recovery, cost control | Deleted photo recovered; $0.12 a month estimate |
| 5 | [Choosing a Region from West Africa](./05-region-and-cost-analysis) | Strategic analysis | Fastest option was 53 ms quicker and 26% dearer |
| 6 | [Comparing three ways to run code](./06-compute-model-comparison) | Service selection | Three models compared with measured results |

---

## Skills demonstrated

**Cloud architecture:** Amazon VPC, EC2, Auto Scaling, Lambda, S3, RDS, multi-zone design, Region selection

**Infrastructure as code and automation:** CloudFormation, EventBridge, Lambda (Python), AWS CLI, Bash

**Security:** IAM roles and least privilege, security groups, network ACLs, KMS encryption, TLS, Parameter Store

**Monitoring:** CloudWatch metrics, logs, dashboards and alarms, SNS notifications, load testing

**Professional skills:** adaptability, critical review of requirements, clear technical communication, ethical decisions about access and data

---

## Reflective summary

I came to this course as someone who keeps systems running. For years my work began when something broke. Cloud architecture asked me to begin earlier, with the question of how a system should behave on the day it fails.

**Constraints taught me more than instructions did.** AWS could not verify my local payment card at first, so I started with free simulators. When I had an account, it was limited to Stockholm. Several course instructions assumed an American Region and did not work in mine. I could not simply follow steps. I had to know what each setting was for, and that is where most of my learning happened.

**Evidence matters more than configuration.** The clearest lesson came from an alarm that looked correct and could never have sounded, because it searched for words the system never wrote. Nothing on the screen gave a warning. From then on, each control in these projects was judged by a test: a refused upload, a refused connection, a server terminated on purpose, an alarm made to fire.

**Security is a series of small decisions.** Defaults were sometimes better than I expected, such as storage that is encrypted automatically. Others were far too generous, such as a role with access to almost every service. Under the shared responsibility model those choices belong to the customer, and I now see access as an ethical question as well as a technical one. People trust an organization with their information, and wide access breaks that trust before any attacker arrives.

**This course completed a sequence.** Database engineering taught me how data should be organized. Process automation taught me how work should move between systems. Cloud architecture taught me where those systems should live, who may reach them and how they recover. Together they describe the engineer I am becoming.

There is still work to do. These are laboratory builds, and I have named their gaps openly: plain HTTP, single servers and a role that was too broad. My next steps are automated deployment, where changes are tested before they reach a live system, and cloud security. At WE-CARE I want to begin with three modest habits: write infrastructure down, give each account only the access it needs, and attach a tested alert to every important system.

---

## Repository contents

| Folder | Contents |
|---|---|
| `01-` to `06-` | Project write ups with diagrams, screenshots and source files |
| [`portfolio/`](./portfolio) | The full portfolio as one PDF |
| [`resume/`](./resume) | Updated resume, previous resume and a side by side comparison |

---

**Contact:** weahturvon@gmail.com · Monrovia, Liberia · [github.com/sessenon](https://github.com/sessenon)
