1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Sites](Sites_95651346.html)</span>

<span id="title-text"> ZIPKIN : LINE </span>
============================================

Created by <span class="author"> HUY DO</span>, last modified on Jan 04, 2019

### <span style="color: rgb(51,102,255);">Introduction and Scope</span>

-   <span>At LINE, we have few hundreds of engineers on dozens of teams managing dozens of services. 1.5 engineer works on distributed tracing. Almost all services are in Java, some are in Erlang.</span>
-   <span>At LINE, we use &lt; 5% of infra cost and &lt; 1% of human cost to maintain our observability stack includes:</span>
    -   <span>Metrics (~ 50 millions metrics) (in-house build using opentsdb / mysql)</span>
    -   <span>Logging (in-house build using elasticsearch)</span>
    -   <span>Tracing (Using openzipkin)</span>
-   Primary integration point with zipkin is <a href="https://github.com/line/armeria" class="external-link"><span style="color: rgb(17,85,204);">armeria</span></a><span style="letter-spacing: 0.0px;">, which has native support for instrumenting server and client requests.</span>
    -   Some users using spring sleuth, and some using envoy to send span

### <span style="color: rgb(51,102,255);">System Overview</span>

-   <span>Instrumentation</span>

    -   <span>Use Brave for instrumentation. </span>

    -   <span>Most instrumentation happens within armeria, which instruments server and client requests.</span>

    -   <span>Other standard brave adapters used include mysql.</span>

    -   <span>Custom brave adapters have been implemented for data stores like redis, mongo.</span>

    -   <span>Custom reporter that uses armeria RPC-over-HTTP2 (Thrift) to send spans</span>

-   <span>Data ingestion</span>

    -   <span>Primary transport is normal HTTP2, as used by armeria for RPC</span>

    -   <span>Monitoring API server between all instrumented servers and the data store.</span>

        -   <span>Implements zipkin-api as well.</span>

        -   <span>Exposes zipkin-ui as well</span>

        -   <span>Fully asynchronous, non-blocking</span>

    -   <span>API is a simple thrift service with a union of two fields</span>

        -   <span>binary encoded\_spans - Spans that have already been serialized as a list of zipkin thrift spans. This would be the result of using zipkin-java’s ThriftCodec. This field is prefered for languages with good implementations of zipkin already.</span>

        -   <span>list &lt;zipkin.Span&gt; spans - Spans that can be filled in by filling in generated language code. This should be useful for languages that don’t have implementations of zipkin as they can just fill in the generated code without worrying about duplicating models + business logic. Not used yet, but probably would be used from erlang.</span>

-   <span>Data store and aggregation</span>

    -   <span>Elasticsearch cluster - 6 nodes on physical machines with xeon CPUs, 32GB ram, 6 SAS HDDs each</span>

    -   <span>Use elasticsearch’s Curator tool with cron to clean up indexes that are more than a week old</span>

    -   <span>Monitoring API server uses zipkin’s elasticsearch-storage to write spans into elasticsearch with no extra processing.</span>

    -   <span>Best effort - randomly lost spans will be lost (no separate storage like kafka)</span>

    -   <span>In practice, don’t see many failures</span>

-   <span style="letter-spacing: 0.0px;">UI part: we created <a href="https://github.com/line/zipkin-lens" class="uri" class="external-link">https://github.com/line/zipkin-lens</a> to fit our usage and and moved it to openzipkin.</span>

### <span style="color: rgb(51,102,255);">Goals</span>

-   Best effort - as long as latency investigation can happen, occasional broken traces isn’t a big deal.

-   Eventually want to instrument all servers - currently only instrumenting one team’s servers which is comprised of several services each with dozens of serving machines.

-   Will need erlang instrumentation

### <span style="color: rgb(51,102,255);">Current Status (10-2018)</span>

-   Ingest rate is around 8000 spans per sec

### <span style="color: rgb(51,102,255);">Service name</span>

At LINE, service name is created freely by our users. Mostly user likely to create service name to represent their cluster purpose, like "bot-frontend-service" or "shop-ownership-service". 

### <span style="color: rgb(51,102,255);">Site-specific tags</span>

The following are span tags we frequently use in indexing or aggregation

<table>
<thead>
<tr class="header">
<th>Tag</th>
<th>Description</th>
<th>Usage</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>instance-id</td>
<td>Our company-wide naming for project</td>
<td><br />
</td>
</tr>
<tr class="even">
<td>instance-phase</td>
<td>Our company-wide naming for enviroment</td>
<td><br />
</td>
</tr>
</tbody>
</table>

Comments:
---------

<table>
<colgroup>
<col width="100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><span id="comment-95652460"></span>
<p>Maybe tapper can help if your erlang services are <span style="color: rgb(36,41,46);">Elixir</span> <a href="https://github.com/Financial-Times/tapper" class="uri" class="external-link">https://github.com/Financial-Times/tapper</a></p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by adriancole at Oct 23, 2018 07:06
</div></td>
</tr>
</tbody>
</table>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
