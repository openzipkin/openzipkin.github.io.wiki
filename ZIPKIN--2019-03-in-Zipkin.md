1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[LastMonthInZipkin](LastMonthInZipkin_97553078.html)</span>

<span id="title-text"> ZIPKIN : 2019-03 in Zipkin </span>
=========================================================

Created by <span class="author"> Adrian Cole</span> on Apr 08, 2019

We began March with a welcome. <a href="https://lists.apache.org/thread.html/ea022001ee07bc785bc728e110f774d7097941aac879e3e97116f00a@%3Cdev.zipkin.apache.org%3E" class="external-link">Jorge Esteban Quilcate Otoya is now a committer and project team lead</a>. Jorge also doubles as our Kafka expert and routinely presents at conferences. He's recently <a href="https://www.confluent.io/blog/importance-of-distributed-tracing-for-apache-kafka-based-applications" class="external-link">blogged about tracing and kafka</a>, too! If you've not yet met Jorge, stop by <a href="https://gitter.im/openzipkin/zipkin" class="external-link">gitter</a>or send him a congrats <a href="https://twitter.com/jeqo89" class="external-link">tweet</a>!

Next, we held a workshop at Salesforce. It focused on topics including data quality and the future of zipkin-js. Thanks very much to <a href="https://github.com/cwensel" class="external-link">Chris</a> for assembling things together, and introducing us to his teammates. Read [Mapping into Zipkin data](2019-03-11-Tapping-into-Zipkin-data_100833346.html) for notes on topics discussed. Right after the workshop, [Medidata](Medidata_97551164.html) gave us a nice treat: their site doc now includes their Amazon bill! As users ask a lot about the cost of tracing, it is handy to have a point of reference.

Other good news is that <a href="https://github.com/openzipkin/zipkin4net" class="external-link">zipkin4net</a>, our .net library, is back in business. During our workshop, we discussed the dilemma that happens often in open source: the original authors of the project were no longer in a position to continue it. Thanks very much to Medidata for stepping up and re-owning this project. Specifically, <a href="https://github.com/jcarres-mdsol" class="external-link">Jordi</a> drove things including fixing api keys to get a release out on Nuget. Thanks so much!

The middle of March focused on migrating more code to the Apache Software Foundation, specifically another repo move. <a href="https://github.com/apache/incubator-zipkin-brave-cassandra" class="external-link">brave-cassandra</a> was our first Apache Incubating source release of code actually used in production. If you are interested in getting more Cassandra in your traces, give it a shot! We are planning to move the core zipkin repositories next.

Last, but not least, <a href="https://github.com/openzipkin-contrib/play-zipkin-tracing" class="external-link">play-zipkin-tracing</a> moved into our openzipkin-contrib org. Thanks very much to <a href="https://github.com/shimamoto" class="external-link">Shimamoto</a> and <a href="https://github.com/takezoe" class="external-link">Takezoe</a>for continuing to support this in a place where non-employees can contribute!

Before we round up, let's chat on a few things we need community input for.

-   Currently, we use Apache Spark to do "after the fact" processing of the service dependency graph. This means data are pulled from storage, usually like a batch job. Note, we also have projects for streaming aggregation, but after-the-fact is still default. Not everyone knows Spark well enough to support particularly cluster related troubleshooting. If you can contribute Spark support, please <a href="https://lists.apache.org/thread.html/0c7912a26f13114e952a43101bcd12973d59c523584d07f287cf8ee7@%3Cdev.zipkin.apache.org%3E" class="external-link">contact us</a>!
-   Adding a new default for moving trace data from apps to Zipkin is an important decision. We've had interest and code contributions for Apache ActiveMQ. If you would test and use this in production, please respond back to one of the issues listed on the <a href="https://lists.apache.org/thread.html/633694cdd495c50868debaa7cfe6f7193dc90bbfb6c3c13cffa91c1b@%3Cdev.zipkin.apache.org%3E" class="external-link">related mail thread</a>.
-   Our Java instrumentation project, Brave, has a pull request awaiting votes for Alibaba Druid support. We need to see more interest before polishing this into the default build. If you would trace Alibaba Druid with Brave, please add your feedback <a href="https://github.com/openzipkin/brave/pull/882" class="external-link">here</a>.

### Roundup

Here's a quick round of notable updates, broken down by org and repository.

ASF repositories:

<a href="https://github.com/apache/incubator-zipkin-brave-cassandra" class="external-link">brave-cassandra</a> first ASF incubating release v0.10.2

OpenZipkin repositories:

<a href="https://github.com/openzipkin/brave" class="external-link">brave</a> fixes a number of subtle bugs

<a href="https://github.com/openzipkin/docker-zipkin" class="external-link">docker-zipkin</a> is now using distroless JRE 11

<a href="https://github.com/openzipkin/zipkin" class="external-link">zipkin</a> uses Armeria for its http engine and includes a "Preview Lens UI" button

<a href="https://github.com/openzipkin/zipkin4net" class="external-link">zipkin4net</a> includes route filtering for Owin and AspNetCore middleware

<a href="https://github.com/openzipkin/zipkin-aws" class="external-link">zipkin-aws</a> is developing a DynamoDB storage engine (our first SaaS-only storage)

<a href="https://github.com/openzipkin/zipkin-gcp" class="external-link">zipkin-gcp</a> Stackdriver storage now uses Armera implementation (instead of google grpc-netty library)

<a href="https://github.com/openzipkin/zipkin-go" class="external-link">zipkin-go</a> now runs against go 1.12 and gRPC 1.17

<a href="https://github.com/openzipkin/zipkin-js" class="external-link">zipkin-js</a> drops Node.js 6 support and adds got and axios instrumentation

<a href="https://github.com/openzipkin/zipkin-reporter-java/" class="external-link">zipkin-reporter-java</a> removes redundant batching in the Kafka transport

<a href="https://github.com/openzipkin/zipkin-ruby" class="external-link">zipkin-ruby</a> supports v2 format and improves http status handling

OpenZipkin contrib repositories:

<a href="https://github.com/openzipkin/zipkin-php" class="external-link">brave-ratpack</a> fixes an trace scope issue working with promises

<a href="https://github.com/openzipkin-contrib/play-zipkin-tracing" class="external-link">play-zipkin-tracing</a> release includes Akka 2.5 and Play 2.7 support

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
