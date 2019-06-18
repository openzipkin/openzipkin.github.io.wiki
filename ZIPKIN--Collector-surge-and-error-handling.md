1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Designs](Designs_93323884.html)</span>

<span id="title-text"> ZIPKIN : Collector surge and error handling </span>
==========================================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Apr 10, 2019

A number of github issues have been raised, usually about Elasticsearch being over capacity and what to do about it. This topic will explore various options and what they can or cannot solve.

Call Semaphore
--------------

As of <a href="https://github.com/openzipkin/zipkin/issues/1760" class="external-link">October 2017</a>, the Elasticsearch implementation of storage includes a Semaphore to limit requests.  When Zipkin is configured to collect span data from a polling source such as Kafka or RabbitMQ this Semaphore should be relatively transparent and not affect collection rates in any capacity.

However, when using an RPC collector (such as HTTP), Zipkin can’t control the ingestion rate natively.  As a result, requests to store span information will be eagerly dropped in order to avoid excessively queueing results and eventually causing an OutOfMemoryError.  An alternative problem that can come up with this approach would be: if 200 servers send span information at the same time and the Semaphore is set to 64 requests, even if the number of spans is small, 136 of them will drop.  That much data wouldn’t cause Zipkin itself to die.  Probably worse, the StorageComponent being written too may have also been able to handle that load without issue.  Increasing the Semaphore count seems like an obvious solution but if Zipkin is running in a cluster then it is hard to know how to tune the Semaphore appropriately so requests aren’t excessively dropped and storage isn’t overburdened.

SpanConsumer queue
------------------

In application instrumentation, if each application thread would directly report span information then you would have a surge in traffic to Zipkin. To avoid this, we have an AsyncReporter with a buffer of fixed length and only a single clearing thread to send data to Zipkin. Usually, the backlog can be processed by a blocking flush loop. even if only one thread is doing that.

The AsyncReporter helps ensure load to Zipkin that is created from several clients is evenly applied so as to minimize DDOS-like issues.   However, two situations can arise that would cause issue:

1.  The AsyncReporters some how report in lock-step; meaning all of them get on the same cycle of reporting at the same instant. This is a highly unlikely scenario but can intermittently happen as buffers are flushed due to exceeding their size bound instead of a time bound.
2.  In situations where there are many short-lived JVM processes (instead of long-lived web services), the AsyncReporter doesn’t have time to really manage the sending of span data. This entirely nullifies its usefulness.

When reporting to Zipkin via a buffered protocol such as a message queue (e.g. Kafka), the above scenarios shouldn’t be problems as Zipkin can happily poll at its own rate.  The issue, again, arises when reporting over RPC (e.g. HTTP) where there is no buffer in the middle.  In these situations, wrapping the SpanConsumer with a small, bounded queue (possibly the same one AsyncReporter uses) can help avoid the tip of spike requests being dropped due to aggressive measures to keep Zipkin alive.  This queue wouldn’t alleviate all issues as it could still fill up.  But, assuming the Storage is operating in optimal conditions, there is a distinct possibility it would be able to ingest all the spans without issue.  To a certain extent, a queue like this would change the problem of HTTP into one similar to how we address Kafka, except that the queue is not durable or checkpointed etc.

Overload Errors
---------------

Certain storage implementations such as Cassandra and Elasticsearch can return exceptions related to an overload status. If we normalized this type of exception, it is possible that buffered collectors can decide to push back failed spans onto their queue.  Care needs to be taken with Elasticsearch specifically, as it can partially succeed with bulk requests!

Design Concerns
---------------

### Do not block push clients

The most common push transport is HTTP. It may seem handy to block a client until capacity is available for storage, but this can recreate problems we avoided with a lot of work in the past. This prior art included more efficient decoders, async storage options, and returning 202 accordingly. Here are some concerns to keep in mind and why blocking clients can be problematic:

-   Not all span reporters are written well. In some cases they block production threads. Blocking clients all the way until storage would cause more damage here.
-   Even async reporters are not routinely blocked for a long time. A large client-side backlog can in itself cause some side effects, eventhough these should be minimal.
-   Blocking can cause concerns such as thundering herd once capacity is restored, depending on how things are implemented.

It is possible to design things in such a way that these and other concerns not mentioned are minimized, but anything that suggests blocking clients should be considered very carefully. One goal of observability is to do no harm. That's why spans are allowed to drop. It is likely a better optimization to buffer differently as opposed to blocking.

(place alternate points of view/ counterpoints here.. ideally with examples as blocking would be a huge change)

Comments:
---------

<table>
<colgroup>
<col width="100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><span id="comment-110694687"></span>
<p>Thanks for sharing this, <a href="https://cwiki.apache.org/confluence/display/~adriancole" class="confluence-userlink user-mention">Adrian Cole</a> , I think that the goals you highlighted (don't block client and essentially do no harm) are the ones the design should prioritize. The buffering is helping in many cases, but by and large, at some point the collector may not able to keep up. I often see RocksDB (rarely LevelDB) to be used as on-disk buffers in cases when memory buffers are getting overflowed. It may give the collector a bit of breathing room before starting to drop the spans. Do you think it could be an option to explore? Thanks.</p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by reta at Apr 11, 2019 01:02
</div></td>
</tr>
<tr class="even">
<td><span id="comment-110694693"></span>
<p>personally I don't want us to take on responsibility of implementing a lot of buffering code, certainly a non-goal of mine. We rarely have anyone maintaining the collector code as it is.</p>
<p><br />
</p>
<p>What I'm hoping for is that we can re-use or incorporate approaches that carefully leverage other work we have done, or that others have done. Meanwhile I really hope people can start pushing on the larger source of the problem which is in my opinion ineffective buffering on elasticsearch that everyone is walking around by looking at their queue full as a new queue we should be maintaining.</p>
<p><br />
</p>
<p>that's my personal 2p anyway</p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by adriancole at Apr 11, 2019 01:19
</div></td>
</tr>
</tbody>
</table>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
