1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Sites](Sites_95651346.html)</span>

<span id="title-text"> ZIPKIN : Medidata </span>
================================================

Created by <span class="author"> jordi</span>, last modified by <span class="editor"> Yohei Kitamura</span> on Mar 22, 2019

### <span style="color: rgb(51,102,255);text-decoration: none;">Introduction and Scope</span>

-   <span style="color: rgb(0,0,0);text-decoration: none;">Medidata is the largest provider of software for clinical trials. </span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We have around 100 services, written in different languages.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Medidata is an early adopter of OpenZipkin contributed code to the C\# and Ruby client libraries. </span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Currently in maintenance mode, no engineer working full time but we still maintain the Ruby zipkin client.</span>

### <span style="text-decoration: none;color: rgb(51,102,255);">System Overview</span>

-   <span style="color: rgb(0,0,0);text-decoration: none;">Instrumentation. We support Ruby, C\#, Java, Scala and Python. We deploy in containers and in AWS lambda.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Data ingestion. Traces are sent to the Zipkin server using the HTTP API and AWS SQS. </span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Data storage. We use Elastic search instances managed by AWS for storage. We sample 100% so we check anything that in logs or other systems looks wrong.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We add trace ids and span ids to all our log messages.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We have different stages, develop stages send traces to different zipkin servers than production. Each stage has its own Zipkin server and ElasticSearch cluster which is dimensioned depending on the traffic of the stage.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We visualize traces in the standard opensource Zipkin UI. We deploy its container as it is.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We have a service reading the tracing information from ElasticSearch, comparing it with performance objectives in APIs and issuing alerts when performance degrades.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">We have a service  to visualize important workflows through the system. These workflows are created adding tags to the traces.</span>

### <span style="color: rgb(51,102,255);text-decoration: none;">Goals</span>

-   <span style="color: rgb(0,0,0);text-decoration: none;">Near term: Improve our tooling consuming tracing information. Add more interesting tags to track more complex workflows.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Near term: Add User/API key information to traces so they are easily mappable to clients.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Mid term: Extend tracing to services still not using it.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Mid term: Improve tracing of async and background processes</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Long term: Move to use 128 bits Trace IDs so we can be compatible with AWS X-Ray.</span>

### <span style="color: rgb(51,102,255);text-decoration: none;">Current Status (April 2020)</span>

Per [Elasticsearch doc](https://www.elastic.co/guide/en/elasticsearch/plugins/master/cloud-aws-best-practices.html), "Instance Store" is recommended for ES instances so we've switched to [`i3.xlarge.elasticsearch`](https://aws.amazon.com/ec2/instance-types/i3/):

-   Zipkin (version 2.21.0)
    -   Instance: Running on AWS ECS with 1GB of memory, 2 services
-   Elasticsearch (version 7.1)
    -   Instance: i3.xlarge.elasticsearch (950GB) x 3
    -   Number of shards: 3
    -   Dedicated master instances: enabled with c4.large.elasticsearch x 3
-   Retention days: 30 days
-   Total cost: $1,864/month

### <span style="color: rgb(51,102,255);text-decoration: none;">Current Status (March 2019)</span>

We have experienced some performance issues, we were able to ingest 200 spans/second with 0.3% being dropped. With 190spans/second the drop rate was 0.2% so we think we were close to the ingestion limit for the following setup (all in AWS terms):

-   Zipkin (version 2.9.4)
    -   Instance: Running on AWS ECS with 4GB of memory, 1 service
-   Elasticsearch (version 5.5)
    -   Instance: r4.large.elasticsearch x 4
    -   Storage: 200GB (EBS) / instance
    -   Number of shards: 1
    -   Dedicated master instances: disabled
-   Retention days: 100 days
-   Total cost: $800/month

To resolve the issues, we have upgraded instances and reduced retention days as follows:

-   Zipkin (version 2.9.4)
    -   Instance: Running on AWS ECS with 8GB of memory, 2 services
-   Elasticsearch (version 5.5)
    -   Instance: m4.xlarge.elasticsearch x 3
    -   Storage: 500GB (EBS) / instance
    -   Number of shards: 3
    -   Dedicated master instances: enabled with c4.large.elasticsearch x 3
-   Retention days: 30 days
-   Total cost: $1,600/month

### <span style="color: rgb(51,102,255);text-decoration: none;">Current Status (November 2018)</span>

-   <span style="color: rgb(0,0,0);text-decoration: none;">Some legacy services still do not use Zipkin but all new infrastructure does.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">Currently we are ingesting 16 GB/day. We store for 100 days. Ingestion rate is 100%</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">New services use Zipkin so we are growing organically with the organization.</span>
-   <span style="color: rgb(0,0,0);text-decoration: none;">The Elastic Search cluster is used by Zipkin and other tools build on top of that data. Logs are stored separately.
    </span>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
