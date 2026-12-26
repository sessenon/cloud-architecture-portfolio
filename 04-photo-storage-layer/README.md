# Project 4: Photo Storage Layer for a Mobile App

*Storage design, data protection and cost control*

## Objective

Design the storage behind CloudFrame, a fictional photo sharing app: a place for the photos and a place for user and album data, both encrypted, private and affordable.

![Architecture diagram: photos in S3, user data in RDS, credentials in Parameter Store](./architecture.png)

## Approach and methodology

Photos went to Amazon S3, because they are whole files found by name. Users, albums and sharing rules went to PostgreSQL on Amazon RDS, because they are related records that change one field at a time. The database row holds the key that points to the photo.

Versioning and lifecycle rules were designed as a pair. Versioning makes a deletion reversible. The lifecycle rules move photos to cheaper storage after 30 days and remove old versions after 90, so that safety does not increase the bill forever.

![Two lifecycle rules enabled on the bucket](./lifecycle-rules.png)

## Tools and technologies

Amazon S3, RDS for PostgreSQL, AWS KMS, Parameter Store, AWS Pricing Calculator, CloudShell, psql, Lucidchart

## Challenges and resolutions

- **Small files skip lifecycle rules.** Objects under 128 KB are not moved by default, so testing used a 194 KB photo.
- **Many secure defaults were already on.** The task became verification: confirm encryption, blocked public access and required TLS rather than assume them.
- **Choosing where to keep the password.** Parameter Store was free and encrypted. Secrets Manager rotates passwords automatically but charges for each secret. Parameter Store suited the lab, and Secrets Manager would suit production.

## Outcome

**A deleted photo was recovered.** S3 had only placed a marker on top of it. Removing the marker brought the photo back unchanged.

![A delete marker sitting above the original photo](./delete-marker.png)

**Encryption in transit was tested both ways.** A verified TLS 1.3 connection was accepted, and the same login without encryption was refused.

![Connection test: TLS accepted, unencrypted login refused](./tls-enforced.png)

**The storage estimate was $0.12 a month** for 5 GB, 1,000 uploads and 10,000 views.

![AWS Pricing Calculator estimate](./cost-estimate.png)

## What I learned

A default that nobody has checked is an assumption. I also learned that cost is part of the design: at real scale, views and data transfer would outgrow storage, so a content delivery network belongs in front of the bucket.

## Career alignment

This project links my database engineering background to cloud platforms. Choosing the right store for each kind of data, then protecting it and pricing it, is daily work for a data or cloud engineer.
