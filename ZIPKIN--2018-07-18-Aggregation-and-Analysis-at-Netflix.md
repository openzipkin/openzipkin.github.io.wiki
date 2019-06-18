1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Workshops](Workshops_93323491.html)</span>

<span id="title-text"> ZIPKIN : 2018-07-18 Aggregation and Analysis at Netflix </span>
======================================================================================

Created by <span class="author"> Adrian Cole</span> on Sep 17, 2018

These are notes that Adrian and Nara put together while Nara was "on holiday" in Singapore.

<span style="color: rgb(0,0,0);">Aggregation and Analysis</span>
----------------------------------------------------------------

### <span style="color: rgb(67,67,67);">Common questions for immediate data (one level deep)</span>

<span style="color: rgb(0,0,0);">Default to 2hrs ago</span>

<span>List all service names \*since a specific time\*</span>

-   <span>CHAP (automation platform) might need to know the services used in the last day</span>

<span>List all the cluster names</span>

<span>List the immediate downstream</span>

<span>What percentage of requests had a hystrix command for traffic type LOLOMO?</span>

-   <span>So questions like this could be used to tell how much a specific call pattern are used. Currently, this can be queried against metrics.</span>

<span>List services that use a service, grouped by hystrix command and vip</span>

-   <span>Key here is that there are multiple grouping conditions</span>

-   <span>For example, how many times a service is called with a given command on one IP</span>

-   <span>If we are able to do ancestor query, we could ask for requests to edge for the play service. This is impossible for data that can only be viewed at a single link</span>

### <span style="color: rgb(67,67,67);">Link based search vs Path based search</span>

<span><span>
</span></span>

<span style="color: rgb(0,0,0);">Link based search seems helpful and it is for looking at the direct upstream. Secondarily, the service name isn’t useful by itself. For example, availability zone or cluster name is often a more meaningful query.</span>

##### <span style="color: rgb(102,102,102);">Questions that require the entire trace</span>

<span><span>
</span></span>

<span style="color: rgb(0,0,0);">Note: a lot of these questions might involve long periods of waiting, as they need to map reduce possibly the whole repo. However, it begs a question of a trace query language. Using a query like this could also work around practical limitations on the amount of tags you can place on metrics.</span>

<span style="color: rgb(0,0,0);">These questions below are from edge team. Tracing isn’t as useful for mid and data service folks due to sample rate and other factors limiting the analytics. Instead they use normal metrics. If we could get to a point of an “around the service” perspective, it would be more useful to folks deeper in the call chain.</span>

<span>What percentage of edge requests have at least one mid-tier retry?</span>

-   <span>This means you need to look at the siblings (to satisfy mid-tier and also to know it was a retry).</span>

-   <span>Also, this is complex because you need to map reduce per trace in order to satisfy the percentage goal.</span>

<span>Break out response status at edge by number of mid-tier retries</span>

<span>For example, are there any requests that have 9 mid-tier retries.. Do any ever return 200?</span>

-   <span>Tricky part here is that you need to look at the count of retries per-link, not retries per trace</span>

<span><span>
</span></span>

<span style="color: rgb(0,0,0);">I’m the owner of the subscriber service, and I want to show metrics, logs and cloud trail events. I want to understand why my service is slow, so I want to look a level down, possibly traversing downwards.</span>

<span style="color: rgb(0,0,0);">Another scenario is I want to know my entire downstream topology for topology purposes. Also chaos injection.. Will want to know who all are impacted (opposite.. by looking up)</span>

<span style="color: rgb(0,0,0);">Service aggregation in most simplest terms could be improved by partitioning by root span name. This will identify the “edge requests”. However, the actual request topologies are needed to ask the questions of which downstream were created by a specific edge service. Links can’t answer that, unless you are literally the service directly underneath the edge.</span>

<span style="color: rgb(0,0,0);">Answering happens-before questions on a path basis need aggregates either post fact or as they occur.</span>

##### <span style="color: rgb(67,67,67);">Answers path based search can answer, but link based cannot</span>

<span style="color: rgb(0,0,0);"> </span>

<table>
<colgroup>
<col width="100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><table>
<caption> </caption>
<tbody>
<tr class="odd">
<td><img src="assets/images/93323840/93323842.png" class="gliffy-macro-image" /></td>
</tr>
</tbody>
</table></td>
</tr>
</tbody>
</table>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Assuming the above graph is directed, you can see links such as A → S and S → Y, but you can't tell if any calls from S → Y were caused by A or even B. For example, it could have been a mid-tier originated call. Conversely is also true. You can't tell if a call from A → S will end up calling X, Y or Z as it could terminate at S! So a full trace can answer certain questions that links cannot.</span>

##### <span style="color: rgb(0,0,0);">Modeling path aggregates in json</span>

<span style="color: rgb(0,0,0);">Assuming we have the above service graph, link based aggregates are simpler. We have a list of each source/destination pair along with data we want to aggregate, such as count, latency histogram or error flags.</span>

``` syntaxhighlighter-pre
{"parent": "A", "child": "S", "callCount": 12 ...},
{"parent": "B", "child": "S", "callCount": 3 ...},
{"parent": "S", "child": "X", "callCount": 12 ...}
...
```

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Path aggregates by nature they differentiate on the ancestry of the call. A naive way is to just consider the path and one contextual fact, such as the service name, and delimit to include every path segment. Each full path is a separate aggregate. When modeled like this LIKE or prefix queries can be used for cheap summaries. For example "%A|S%" can summarize all traffic that went through the link A → S, and <span style="color: rgb(0,0,0);">"%A%S%" would get all traffic including proxies or loopback.</span></span>

<span style="color: rgb(0,0,0);">
</span>

``` syntaxhighlighter-pre
{"path": "A|S|X", "callCount": 6 ...},
{"path": "A|S", "callCount": 6 ...},
{"path": "B|S", "callCount": 3 ...},
{"path": "S|X", "callCount": 6 ...},
...
```

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Path aggregates are more voluminous when more context is needed to identify a specific service. For example, the operation or cluster name. This makes a simple path unusable, rather a quite larger representation. A small change in one node's version for example creates a new aggregate. For this reason, you'd prefer to have the least facts possible.. only those you'd query on, at least if using this approach to aggregation.</span>

<span style="color: rgb(0,0,0);">
</span>

``` syntaxhighlighter-pre
{[
   {"cluster": "A-v32", "service": "A", "operation": "/users/{userId}"},
   {"cluster": "S-v31", "service": "S", "operation": "/profile/users/{userId}"},
   {"cluster": "X-v31", "service": "X", "operation": "/store/users/{userId}"}
 ], "callCount": 3 ...},
 [
   {"cluster": "A-v32", "service": "A", "operation": "/admin/users/{userId}"},
   {"cluster": "S-v31", "service": "S", "operation": "/profile/users/{userId}"},
   {"cluster": "X-v31", "service": "X", "operation": "/store/users/{userId}"}
 ], "callCount": 2 ...},
 [
   {"cluster": "A-v31", "service": "A", "operation": "/users/{userId}"},
   {"cluster": "S-v31", "service": "S", "operation": "/profile/users/{userId}"},
   {"cluster": "X-v31", "service": "X", "operation": "/store/users/{userId}"}
 ], "callCount": 1 ...},
...
```

Note that cheap wins are available as well. For example, even with link-based aggregate, you can partition based on edge-operation which can answer questions about the origin of traffic with less complexity than a full path aggregate:

``` syntaxhighlighter-pre
{"root": "/users/{userId}", "parent": "A", "child": "S", "callCount": 4 ...},
{"root": NULL, "parent": "A", "child": "S", "callCount": 10 ...},
{"root": "/admin/users/{userId}", "parent": "A", "child": "S", "callCount": 2 ...},
...
```

<span style="color: rgb(0,0,0);">
Two tier Sampling (completely different topic)</span>
-----------------------------------------------------

<span><span>
</span></span>

<span style="color: rgb(0,0,0);">At netflix the edge tier currently uses a zipkin-like service, but 100% sampling. Downstream is 1% How should one handle different tiers which might have different policy?</span>

<span style="color: rgb(0,0,0);">Approach 1: don’t propagate sampling flag</span>

<span style="color: rgb(0,0,0);">In this model, the edge tier does 100% sampling, but strips the sampling flag when propagating downstream. This will cause the next hop to reuse trace IDs, but restart a sampling decision. This works in an edge scenario, but less effective in mid-tier, as you could have inconsistent data.</span>

<span style="color: rgb(0,0,0);">Approach 1a: edge ignores its own sampling decision</span>

<span style="color: rgb(0,0,0);">In this model, the edge makes a sampling decision for downstream, but doesn’t honor it locally. For example, it could be using “firehose” mode to send all data to the system regardless of the 1% decision for downstream.</span>

### <span style="color: rgb(67,67,67);">How to deal with multiple systems with the same trace ID</span>

<span style="color: rgb(0,0,0);">If edge and downstream are on different sampling rates, this could affect the storage decisions including retention policy or even data store choice depending on scale.</span>

<span style="color: rgb(0,0,0);">Approach 1: merge the data on analysis or UI concerns.</span>

<span style="color: rgb(0,0,0);">In this case, the data goes to two different keyspaces or storage systems. Both systems are joined to get a specific trace, whether that’s a join in spark, or a fan-out query for the api like </span><a href="https://github.com/drolando/zipkin-mux" class="external-link"><span style="color: rgb(17,85,204);">zipkin-mux</span></a>

<span style="color: rgb(0,0,0);">Approach 2: just send them to the same place</span>

<span style="color: rgb(0,0,0);">If you aren’t indexing data, or only doing lookups (ex lookup trace by device ID and request ID), you could just dump the data into the same repo. The 100% traffic will end up with “short traces”, which you’d only know due to the depth of the trace. </span>

Attachments:
------------

<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [servicegraph](attachments/93323840/93323841) (application/gliffy+json)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [servicegraph.png](attachments/93323840/93323842.png) (image/png)

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
