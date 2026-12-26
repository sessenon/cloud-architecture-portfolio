# Project 5: Choosing a Region from West Africa

*Strategic analysis of latency, cost, resilience and compliance*

## Objective

Decide where an organization in Liberia should host its services, using measurements instead of assumptions about distance.

![Regions, Availability Zones and edge locations](./regions-and-zones.png)

## Approach and methodology

Response times were measured from Monrovia to AWS Regions with a public latency test, then compared with the price of the same small server in each place. Resilience and data protection rules completed the decision.

![Measured latency from Monrovia compared with the physical minimum](./latency-from-monrovia.png)

| Region | Response time | Cost per month, one t3.micro |
|---|---|---|
| Africa (Cape Town) | 131 ms | $9.93 |
| Europe (Stockholm) | 184 ms | $7.88 |
| US East (N. Virginia) | 219 ms | $7.59 |

*Measured with CloudPing on November 15, 2026. Prices from the AWS Pricing Calculator, November 2026.*

## Tools and technologies

AWS CLI, CloudShell, CloudPing, AWS Pricing Calculator, Lucidchart

## Challenges and resolutions

My account was limited to one Region by an organization policy. The denial became evidence in its own right: it shows how a company can control cost and keep data in approved countries. The other Regions were compared with public tools.

![Request to another Region denied by policy](./region-policy-denied.png)

## Outcome

- **Fastest:** Cape Town, 53 ms quicker than Stockholm.
- **Trade off:** the same server costs about 26% more in Cape Town than in Stockholm.
- **Surprise:** Cape Town and Ireland are almost equally far from Monrovia, yet Cape Town was 37 ms faster.
- **Recommendation:** host in Cape Town or London, cache book images close to readers, and add a second Region only when recovery needs or regulations require it.

The design below applies the result to an online bookshop. It is a proposal and was not deployed.

![Proposed bookshop design across two zones with a standby Region](./resilient-bookshop-design.png)

## What I learned

Choose a Region by compliance first, then latency, available services and price. Several zones protect against a building failure. Only a second Region protects against a regional failure.

## Career alignment

Most cloud guidance is written for readers near a large Region. Being able to reason from local measurements is useful to any organization serving West Africa, and it is a perspective I can bring to an international team.
