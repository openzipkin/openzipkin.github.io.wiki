1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Workshops](Workshops_93323491.html)</span>

<span id="title-text"> ZIPKIN : 2017-07-05 Zipkin and X-Ray interop </span>
===========================================================================

Created by <span class="author"> Adrian Cole</span> on Sep 17, 2018

We had a video conference to settle some details about X-Ray interop to avoid thrashing. Adrian represented Zipkin while a bunch of Amazon folks offered time for Q/A (Abhishek, Anssi, Bharath, and Davi)

### <span style="color: rgb(67,67,67);">Background on Span Conversion</span>

<span style="color: rgb(0,0,0);">Zipkin’s AWS repo has </span><a href="https://github.com/openzipkin/zipkin-aws/blob/master/storage-xray-udp/src/main/java/zipkin2/storage/xray_udp/UDPMessageEncoder.java" class="external-link"><span style="color: rgb(17,85,204);">conversion mechanisms</span></a><span style="color: rgb(0,0,0);"> to go from less structured </span><a href="https://zipkin.io/zipkin-api/#/default/post_spans" class="external-link"><span style="color: rgb(17,85,204);">Zipkin v2 format</span></a><span style="color: rgb(0,0,0);"> to Amazon’s </span><a href="http://docs.aws.amazon.com/xray/latest/devguide/xray-api-segmentdocuments.html" class="external-link"><span style="color: rgb(17,85,204);">more structured format</span></a><span style="color: rgb(0,0,0);">. </span>

<span style="color: rgb(0,0,0);">One concern is that applications routinely make intermediate spans between an entry and and exit, such as an incoming service call and an outgoing one. These intermediate spans need to be mapped to X-Ray, and notably we need to choose the correct name for these. We need to know the right approach so that things like dependency graphs show properly in the X-Ray UI.</span>

<span style="color: rgb(0,0,0);">Another is remote downstreams. Sometimes clients do not use discovery services, meaning the downstream can be remote and also unidentified. Typically, zipkin will either leave out a remote service name or call it “unknown”.</span>

<span style="color: rgb(0,0,0);">Untypically, there could be instrumentation bugs where a client (exit span) is a child of another client (exit span). In Zipkin’s dependency job, we address this by “skipping up the tree” essentially ignoring accidental layering of client spans. We need to figure out how to address this as notably in the X-Ray sender, we are usually sending a span at a time, not the whole trace or local view of one.</span>

<span style="color: rgb(0,0,0);">Here’s the code</span>

<span style="color: rgb(0,0,128);">if </span><span style="color: rgb(0,0,0);">(span.kind() == </span><span style="color: rgb(0,0,128);">null</span>

<span style="color: rgb(0,0,128);">   </span><span style="color: rgb(0,0,0);">|| span.kind() != Span.Kind.</span><span style="color: rgb(102,14,122);">SERVER </span><span style="color: rgb(0,0,0);">&& span.kind() != Span.Kind.</span><span style="color: rgb(102,14,122);">CONSUMER</span><span style="color: rgb(0,0,0);">) {</span>

<span style="color: rgb(0,0,0);"> <a href="http://writer.name" class="external-link">writer.name</a>(</span><span style="color: rgb(0,128,0);">"type"</span><span style="color: rgb(0,0,0);">).value(</span><span style="color: rgb(0,128,0);">"subsegment"</span><span style="color: rgb(0,0,0);">);</span>

<span style="color: rgb(0,0,0);"> </span><span style="color: rgb(0,0,128);">if </span><span style="color: rgb(0,0,0);">(span.kind() != </span><span style="color: rgb(0,0,128);">null</span><span style="color: rgb(0,0,0);">) <a href="http://writer.name" class="external-link">writer.name</a>(</span><span style="color: rgb(0,128,0);">"namespace"</span><span style="color: rgb(0,0,0);">).value(</span><span style="color: rgb(0,128,0);">"remote"</span><span style="color: rgb(0,0,0);">);</span>

<span style="color: rgb(0,0,0);"> </span><span style="color: rgb(128,128,128);">// some remote service's name can be null, using null names causes invisible subsegment</span>

<span style="color: rgb(128,128,128);"> // using "unknown" subsegment name will help to detect missing names</span>

<span style="color: rgb(128,128,128);"> </span><span style="color: rgb(0,0,0);">writer</span>

<span style="color: rgb(0,0,0);">     .name(</span><span style="color: rgb(0,128,0);">"name"</span><span style="color: rgb(0,0,0);">)</span>

<span style="color: rgb(0,0,0);">     .value(span.remoteServiceName() == </span><span style="color: rgb(0,0,128);">null </span><span style="color: rgb(0,0,0);">? </span><span style="color: rgb(0,128,0);">"unknown" </span><span style="color: rgb(0,0,0);">: span.remoteServiceName());</span>

<span style="color: rgb(0,0,0);">} </span><span style="color: rgb(0,0,128);">else </span><span style="color: rgb(0,0,0);">{</span>

<span style="color: rgb(0,0,0);"> <a href="http://writer.name" class="external-link">writer.name</a>(</span><span style="color: rgb(0,128,0);">"name"</span><span style="color: rgb(0,0,0);">).value(span.localServiceName());</span>

<span style="color: rgb(0,0,0);">}</span>

<span><span>
</span></span>

### <span style="color: rgb(67,67,67);">Related issues</span>

<span><span>
</span></span>

<a href="https://github.com/openzipkin/zipkin-aws/pull/88" class="external-link"><span style="color: rgb(17,85,204);">https://github.com/openzipkin/zipkin-aws/pull/88</span></a><span style="color: rgb(0,0,0);"> “Use local service name as X-Ray subsegment name”</span>

### <span style="color: rgb(67,67,67);">Notes from Meeting:</span>

<span style="color: rgb(0,0,0);">If the intention is to not create a service link, don’t mark the subsegment as remote</span>

<span style="color: rgb(0,0,0);">For the remote name, we can have a fallback model: start with the remote service name, fallback to the hostname (if available), then the span name (because it is already hinted as low cardinality). When there is a problem, correct the remote service name.</span>

<span style="color: rgb(0,0,0);">There is still a problem when there is double instrumentation, because a remote will have a child of remote. Causing intermediate nodes to show up.</span>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
