### Introduction and Scope

The internal IT landscape of the European Commission is well underway to move away from monolithic services and applications into a microservice style architecture. There are many new challenges being faced, observability is one of them and it's considered crucial for a succesful transition.

We have set out to build and support an observability infrastructure stack based around Zipkin / Elasticsearch for tracing, Prometheus / Grafana for metrics and ELK for logging. The team responsible for this is 5 people. In addition to this, each individual service team is encouraged to dedicate resources to observability.

### System Overview
Non-production and production observability data are stored in a separate environment. Each environment has 3 Zipkin nodes backed by a 5 node Elasticsearch cluster for storage. Spans are reported in JSON over HTTP. A dedicated Kafka cluster is being looked at as a transport alternative, to be more resilient to outages. Retention strategy is to keep observability data initially for no longer than a month.

#### instrumentation
We have a mix of JEE, Spring and Spring Boot applications. Spring-cloud-sleuth is by far the most popular for service instrumentation. Front-ends are Angular and use https://github.com/ewhauser/angular-tracing. We have contributed patches there for some of the issues encountered but it still needs more work.

#### data ingestion
All services currently sample at 100%, different sampling strategies will need to be put in place as the infrastructure takes on more data volume but for now it's ok.

### Site-specific data conventions

#### service name
As `spring.application.name` often contains an environment indication,`spring.zipkin.service.name` is used to have the plain service name.

#### site-specific tags
Root span is tagged with an environment id to be able to differentiate between the different non-production environments.

### Goals

#### What near, middle and long term milestones exist?
Near: make teams aware of the value of the observability stack, incentivize them to dedicate resources for observability so that the overall picture of a given trace becomes more complete and includes all aspects of the EC infrastructure.