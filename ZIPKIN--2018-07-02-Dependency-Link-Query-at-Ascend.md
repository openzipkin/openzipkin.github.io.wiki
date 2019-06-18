1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Workshops](Workshops_93323491.html)</span>

<span id="title-text"> ZIPKIN : 2018-07-02 Dependency Link Query at Ascend </span>
==================================================================================

Created by <span class="author"> Adrian Cole</span> on Sep 17, 2018

<span style="color: rgb(0,0,0);">A few Zipkin contributors are present at least 2-3 July. Let’s get some stuff done!</span>

### <span style="color: rgb(67,67,67);">Attendees</span>

<span style="color: rgb(0,0,0);">Raja</span>

<span style="color: rgb(0,0,0);">Lance</span>

<span style="color: rgb(0,0,0);">Adrian</span>

### <span style="color: rgb(67,67,67);">Things we’ll do</span>

<span style="color: rgb(0,0,0);">Kickoff will be Monday morning at </span><a href="https://www.google.com/maps/place/Ascend+Corp/@13.7645075,100.5660015,17z/data=!3m1!4b1!4m5!3m4!1s0x30e29e8f298de4f9:0xeb12a4f83f06fa79!8m2!3d13.7645075!4d100.5681902" class="external-link"><span style="color: rgb(17,85,204);">Ascend</span></a><span style="color: rgb(0,0,0);"> where Raja works. We’ll fill this out with ideas beforehand and also then. Sometime later, we’ll have a dinner as well.</span>

### <span style="color: rgb(67,67,67);">Dependency Link Query</span>

<a href="https://github.com/openzipkin/zipkin/issues/1206" class="external-link"><span style="color: rgb(17,85,204);">Issue 1206</span></a><span style="color: rgb(0,0,0);"> was the first about this (I think)</span>

<span style="color: rgb(0,0,0);">Relationship discovery is difficult for users. For example, they want to understand why errors are on the dependency graph. Right now, if they know to look at the dependency view, they can’t easily understand which traces were associated with these errors. Trying to find out can be a frustrating search because you cannot search by multiple services, much less a service that calls another in order. Lance (SmartThings) and Raja (Ascend) feel it worthwhile to jump from a service dependency link to search results.</span>

#### <span style="color: rgb(102,102,102);">Design</span>

<span style="color: rgb(0,0,0);">The idea is to create a data structure that represents unpacking of dependency links. For example, a dependency link looks like this:</span>

<span style="color: rgb(0,0,0);">{</span>

<span style="color: rgb(0,0,0);">  “parent”: “edge”,</span>

<span style="color: rgb(0,0,0);">  “child”: “mid tier”,</span>

<span style="color: rgb(0,0,0);">  “callCount”: 124,</span>

<span style="color: rgb(0,0,0);">  “errorCount”: 2</span>

<span style="color: rgb(0,0,0);">}</span>

<span style="color: rgb(0,0,0);">In order to facilitate search, we’d need to unpack this into trace IDs:</span>

<span style="color: rgb(0,0,0);">{</span>

<span style="color: rgb(0,0,0);">  “parent”: “edge”,</span>

<span style="color: rgb(0,0,0);">  “child”: “mid tier”,</span>

<span style="color: rgb(0,0,0);">  “callCount”: 124,</span>

<span style="color: rgb(0,0,0);">  “errorCount”: 2,</span>

<span style="color: rgb(0,0,0);">  “traceIds”: \[</span>

<span style="color: rgb(0,0,0);">     “463ac35c9f6413ad48485a3953bb6124”,</span>

<span style="color: rgb(0,0,0);">     “1312321463ac35c9f6413ad48485a395”,</span>

<span style="color: rgb(0,0,0);">   …</span>

<span style="color: rgb(0,0,0);">   \],</span>

<span style="color: rgb(0,0,0);">  “errorTraceIds”: \[</span>

<span style="color: rgb(0,0,0);">     “1312321463ac35c9f6413ad48485a395”,</span>

<span style="color: rgb(0,0,0);">   …</span>

<span style="color: rgb(0,0,0);">   \]</span>

<span style="color: rgb(0,0,0);">}</span>

<span style="color: rgb(0,0,0);">Note that the traceId count will be equal to or less than callCount due to multiple spans per trace ID. For example each call represents an RPC, or a send to a broker. There may be many of these in a single trace. The errorTraceIds field is redundant to traceIds in the same way that errorCount is how many of callCount are in error. We add this separately as the most common question is “What is causing errors on this link?”</span>

<span style="color: rgb(0,0,0);">The data here would need to be created similarly, although more frequently to the current dependency link data. Eventually this will need to be a spark or flink job. For starting experiments, this will be in-memory. The “jump” implies a navigation element on the dependency link view to search results. We may eventually want search support in the main search page or an independent one.</span>

#### <span style="color: rgb(102,102,102);">Parts list</span>

<span style="color: rgb(0,0,0);">To create this, we minimally need the following, which will be changes to the </span><a href="https://github.com/openzipkin/zipkin/tree/link-query" class="external-link"><span style="color: rgb(17,85,204);">link-query branch</span></a><span style="color: rgb(0,0,0);">:</span>

<span>Java library to create the data structure give a list of traces (this could be used just like DependencyLinker is today)</span>

<span>Initially InMemoryStorage aggregation and fetch of this data</span>

<span>Multi-fetch api, similar to GET /api/v2/trace/:traceId except .. well it is a list of trace IDs</span>

<span>Strategy for presenting results</span>

1.  <span>For example right now trace results are only possible in the main search screen. </span>

2.  <span>If we only link view dependency link, we need no further search elements</span>

3.  <span>If we have a separate query, we may need an index of parent-&gt;child to populate the UI similarly to the GET /api/v2/spans?serviceName=:serviceName endpoint</span>

<span>Jump from dependency link view to results view</span>

<span>Spark/Flink job to create the data on normal data stores</span>

#### <span style="color: rgb(102,102,102);">Initial Constraints</span>

##### <span style="color: rgb(102,102,102);">Bucketing of trace ID data into smaller (likely 5m) intervals</span>

<span style="color: rgb(0,0,0);">Dependency link data is currently aggregated daily. We will at some point need to jump to data which is not daily, for example, 5m intervals. Querying by day is not a common use case. So, later we need to expand search into a smaller bucket of time than a day</span>

##### <span style="color: rgb(102,102,102);">Deduplicating logic and aggregation of dependency links</span>

<span style="color: rgb(0,0,0);">The only difference between dependency links today and this data is presence of trace Ids (and almost certainly a bucket less than 24hrs). It should be possible to re-aggregate this data into our normal dependency link data simply by summing whatever the traceID enriched data is into 24hrs windows.</span>

#### <span style="color: rgb(102,102,102);">What this doesn’t do</span>

<span style="color: rgb(0,0,0);">Currently, the input data is parent-&gt;child only (ex. mid tier -&gt; data store), not a complete path (ex edge -&gt; mid tier -&gt; data store). Computing complete paths down to leaf nodes is possible, but out of scope for now. This avoids larger data and also UI elements to disambiguate which type of path one is interested in.</span>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
