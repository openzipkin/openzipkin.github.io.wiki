1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Designs](Designs_93323884.html)</span>

<span id="title-text"> ZIPKIN : Firehose mode </span>
=====================================================

Created by <span class="author"> Adrian Cole</span> on Sep 17, 2018

This is about tracer design where we are recording data, but not necessarily sending to zipkin. The top-level use cases include metrics, span aggregation, sampling to different repositories under different rates.

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The overall idea is that data is collected locally based on some conditions that overlay normal B3 or similar sampling. A hook, possibly named "firehose" is a function of the propagated context and accumulated data about a span. Regardless of if that function processes the data, normal reporting would occur if the normal "sampled" status is true. Some nuance, notably about mutability is discussed as an overhead limiting mechanism.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">While the context is Brave (the java tracer), it could apply to similarly designed tracers in any language provided you ignore subtle idiomatic and runtime related differences. For example, hooks in similar ways could avail the same use cases.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Relevant existing features</span>
-------------------------------------------------------------------------------------------

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Before discussing this, we should introduce what features are in Brave or similarly designed tracers that make some of this easy. Without these parts, later features could be considered cart-before-the-horse.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Trace IDs are generated always by default</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Brave, even when not sampled (to zipkin) generates trace IDs for log correlation. While this feature is likely to be disablable in the future, it allows for consistent traces even with late sampling decisions. Technically, if two sub-graphs sample, you can still stitch them together on trace ID, at the expense of lost parenting (aka virtual root node).</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Extensible TraceContext propagation</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Brave instrumentation propagate a TraceContext object which holds a primary data (analogous to B3 or traceparent), and has a place called "extra" to place extended data into. For example, this extended data area is used to carry details such as in aws-trace-id or tracestate, which don't fit in the \*normal\* place (which only holds primary trace identifiers and sampling status)</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Extensible and composeable propagation plugins</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Propagation plugins can place private data into a TraceContext upon extracting it from headers, and put it back on outbound requests (injecting). This hides data by default, though there are tools folks can opt-into to retrieve values. These propagation plugins can also decorate trace contexts (extra data) as they fork internal to the process, for example, to continue propagating data to children or to stop it. Most importantly, you can compose multiple propagation plugins to for example have two sets of headers simultaneous for the same trace data.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The above imply that we can design features which can overlay the primary sampling status of a trace, including sampling it somewhere else when it is explicitly not chosen for sampling up front. Not all features discussed require the above prerequisites, but they are related.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Use cases</span>
--------------------------------------------------------------------------

### 1 hour customer support

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The initial request for "firehose mode" came from Yelp, Ascend and other sites who wanted to sustainably support 100% sampling for a limited window of time. For example, if retention was limited to an hour, and indexing turned off, you could send data to a different zipkin cluster at full speed.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Here are some example scenarios:</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* functions that act on span data (yelp internal idea)</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* 100% of "skeletal traces", ex only RPC spans (ascend internal idea)</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* server side index disablement (yelp and others with splunk or similar) </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/openzipkin/zipkin/issues/1869" class="uri" class="external-link">https://github.com/openzipkin/zipkin/issues/1869</a></span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* issue leading directly to this doc: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/openzipkin/brave/issues/557" class="uri" class="external-link">https://github.com/openzipkin/brave/issues/557</a></span>

### Propagation based sampling overlays

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">In Netflix, there are concurrent independent tracing systems. Some need to sample at different rates, and some at 100% limited to a number of network hops. By teasing apart the normal sampling function of the primary trace ID, we can support multiple outputs potentially different rates of each.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Here are some example scenarios:</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* edge network samples 100% down 3 hops (netflix internal idea)</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* propagated hint samples 5% of a subgraph relating to services (netflix internal idea)</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Path-based service aggregation</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">A future requirement of Netflix (and a prior feature of Skywalking) was to not only have service links generated from trace data, but also full paths. For example, you would know all the paths a request takes from a specific edge http route, which is different than knowing two service have traffic between them. For this data to be accurate, it would need to be aggregated 100% even if only 0.1% is sampled to zipkin</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Elaboration on path aggregation: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://docs.google.com/document/d/1inII52RwdjcQ1gZnFWGXVE8l9Eo2jilN6x8aTsD_Mpw/edit" class="external-link">https://docs.google.com/document/d/1inII52RwdjcQ1gZnFWGXVE8l9Eo2jilN6x8aTsD_Mpw/edit#</a></span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Notes about link aggregation: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://docs.google.com/document/d/1QulozaBhJemNgy4Db8uIc_1ycSLZufLfNeGW8QQ42vg/edit" class="uri" class="external-link">https://docs.google.com/document/d/1QulozaBhJemNgy4Db8uIc_1ycSLZufLfNeGW8QQ42vg/edit</a></span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Skywalking formerly had this feature, but removed it for simple aggregated links. They removed it because customers were unsure what to do with the data, and also the dimensionality of the paths was staggering. The cost to perform aggregation was also a consideration (ex how many nodes needed to do processing and keep up with backlog at a site like Huawei).</span>

### Metrics aggregation

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Metrics aggregation typically requires 100% data for statistics to be meaningful. While certain things can be extrapolated from a rate, data from requests is not normal distributions either. To get valid 99% or other data, especially from low-volume services, collecting data from all requests are helpful.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">While metrics apis are typically used for this, we've had numerous requests to integrate span metrics, more recently in a way exported to micrometer. Here are a few issues around this request:</span>

-   <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">arbitrary backends: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/spring-cloud/spring-cloud-sleuth/issues/142" class="uri" class="external-link">https://github.com/spring-cloud/spring-cloud-sleuth/issues/142</a></span>

<!-- -->

-   <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">datadog backend: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/spring-cloud/spring-cloud-sleuth/issues/707" class="uri" class="external-link">https://github.com/spring-cloud/spring-cloud-sleuth/issues/707</a></span>

<!-- -->

-   <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">micrometer integration: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/micrometer-metrics/micrometer/issues/435" class="uri" class="external-link">https://github.com/micrometer-metrics/micrometer/issues/435</a></span>

#### Data manipulation

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">When integrating with other sorts of systems, certain dimensions should be low-cardinality and consistent. By providing a way to mutate data prior to reporting, we can leverage other tools, sanitize or otherwise clean the data. This then can go downstream consistently into other sinks such as metrics or service aggregation. Here are a few issues around this request:</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* filtering data: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/spring-cloud/spring-cloud-sleuth/pull/1037" class="uri" class="external-link">https://github.com/spring-cloud/spring-cloud-sleuth/pull/1037</a></span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    \* filtering and mutating data server side: </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/spring-cloud/spring-cloud-sleuth/pull/1037" class="uri" class="external-link">https://github.com/spring-cloud/spring-cloud-sleuth/pull/1037</a></span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Design</span>
-----------------------------------------------------------------------

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The overall design is to allow recording to alternate sinks given a (tracecontext, mutablespan) pair. This hook is primarily controlled by TraceContext.sampledLocal: when this flag is set, any handler will receive the data.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The primary side-effect is that spans usually of type NoOp due to sampling being false.. they can be RealSpan types on account of a local decision. This allows them to collect data needed to pass to the alternate sinks.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">Why "sampledLocal"? That name gives me the idea of something happening only locally that is not propagated downstream.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: The TraceContext type is built with a (primary) sampling decision. sampledLocal means something else is listening for data so record.  It does not imply sampling remote (hence the name), but does not preclude it either. This supports metrics for example, while also supporting any other \*secondary\* trace fields. Propagation implementations can choose to write several headers with different values by looking at other state.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: we will rename sampledLocal and I'll find/replace here</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">Also, is the idea to only ever have up to 2 sinks? Such a flag would let you send spans to a 2nd sink (firehose or whatever), but won't let you have 3. Is that something that might be useful? Not sure about this, maybe it's better to go with the simpler version until someone asks for 2+ sinks.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: This doesn't have any constraits on the sink. You can think of sampledLocal as an OR condition between any local sink that needs data. In fact the test I am working on has 3: Normal 0.1%, propagated conditional 5%, and metrics 100%. There's nothing about sampledLocal that precludes 100 listeners if we needed them, it means there is at least on listener. It is added the way it is to not introduce any more data in the case there are none, as sampledLocal shares the same internal bitflag with other things.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">How to approach recording of data for sinks such as metrics</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Data used by consumers like metrics could be added very late in the span lifecycle. For example, the http route is often added much later than when a span is started. There's a dillemma where we need to make a decision before we know for sure a consumer will need the data or not.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Based on the complexity of this and also prior art not attempting to solve it, we can simplify the problem by focusing on limiting overhead. For example, if we reduce the overhead of recording, it may be fine to record data only to drop it later. We should also be able to know for sure if there are guaranteed to be no consumers of span data.. in this case, obviously we should not record anything.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 b">Add type that allows cheap recording and readback</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 b"></span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Brave has a mutable model called MutableSpan which provides for readback. Mutability is cheaper, and the internal design of the type is more efficient tha</span><span class="author-a-z79zz76zrz69z5xqfxz87zz74zz88zz83zz79z2z76z">n</span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0"> zipkin2.Span. It also allows normalization of data, which can ensure any related sinks have consistent lookup keys. It was named "MutableSpan" not "SpanData" because it is important to highlight the impact of mutability than other factors. In-flight, recorded spans are held in a mapping named "PendingSpans" because other words are not appropriate. For example, pending spans are not necessarily started, so terminology about running or unfinished isn't accurate.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">This was implemented in </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/openzipkin/brave/pull/736" class="uri" class="external-link">https://github.com/openzipkin/brave/pull/736</a></span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0"> later revised as </span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0 url"><a href="https://github.com/openzipkin/brave/pull/744" class="uri" class="external-link">https://github.com/openzipkin/brave/pull/744</a></span><span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0"> clarifying that the MutableSpan type is held while a span is pending, then delivered to a consumer initially just a normal span reporter.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Conditionally recording even when not sampled to Zipkin</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Normal sampling means both headers are propagated and data is sent out-of-band in for example Zipkin's format. In order for other sources to readback data, it needs to be recorded \*even if\* the operations are not being sampled in the more typical sense. We'll call this "local sampling", again understanding normal sampling implies local sampling.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">What does readback data mean?</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: Reading data written, for example, reading back tags written. Since spans can be NoOp (tosses data), being explicit about reading data written is mildly important</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">At the end of the day, we need to ensure a span is not in NoOp state when we have a situation where 0.1% to zipkin is false, but 5% to XXX is true: we need to overlay TraceContext.sampled? with another decision. In order to achieve a consistent decision, attaching a "sampledLocal" decision to the context is simplest. To support both cherry-picking and subgraph models easily, we make this inherited to children by default, but obviously not propagated downstream across network boundaries.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">&gt; we make this inherited to children by default, but obviously not propagated downstream across network boundaries.</span>
<span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">I don't understand this. I thought you wanted to propagate an extra header to inform downstream services that they're being "firehose" sampled.</span>
<span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">If you want this to be service bound, then you can't do the 5% to XXX you were saying above since every service would pick a different 5% and you'd end up with broken and useless traces.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: This is a design for data recording and listeners. It does not require a specific header propagation design. The 5% for a service group will wotk in root or subgraphs, for example playback services. It indeed does not work for arbitrary groupings for reason you mention. However, making it possible to do this does not require one to do it wrong.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: added intro section to clarify this</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">Imo the options are 2: if we only want to support X-B3-Sampled and 100%, then you don't need to propagate an extra header and you can use this localSampled flag. If you want the ability to say 1% is X-B3-Sampled and 5% is firehose sampled, then you need to propagate an header to inform downstream services on what's your decision.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">    AC: True, though again sampledLocal does not describe in any way extra propagation mechanisms. In brave, for example, there's an "extra" place to store state about propagated values. The 5% would store data about that decision into "extra" and the propagation impl would handle it. I think what is confusing possibly, is that we aren't trying to simultaneously design a new header system while dealing with the local data flow. We do know a possible header system, but making that standard wouldn't be smart because it should be practiced. In any case, we'd need to know to make "real spans" or not.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">One other thing that you cannot do with a localSampled flag is ensure a request is NOT firehose traced. Let's say it's a very important request (or a request you really don't care about), with a header you could set it to 0 to tell downstream services to not firehose sample it.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: We currently don't have a header propagation model in mind for "not firehose traced", or any concept of header propagation for a secondary decision. I don't think this precludes this, provided you understand that currently, in Brave, we already have an additional state area named "extra" which is what implementations look at to decide what to do. This is intentionally why the design is a function2 of (traceContext, mutableSpan) as well, as you would indeed need to look at the context to see if some extension relevant to you is present.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Triggering a sampledLocal decision</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The naive approach to signaling a "sampledLocal" decision is a global or scoped flag. For example, a metrics handler's presence could imply trace contexts always have a "sampledLocal" flag set. On the other hand, propagation implementations can also modify this with no changes to existing code.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">For example, sampling overlays can be implemented with Propagation.Factory.decorate, where the decoration adds the sampledLocal flag and propagates hints read later about where to send the data. Notably the latter requires the reporting step to be a function of (traceContext, mutableSpan) as the traceContext is what holds the propagated info.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">One technical question might be: How do you encode potentially multiple sampling decisions? The only place to achieve this is via TraceContext.extra. Technically, you'd make a mapping object of a key to a decision. For example "playback" -&gt; true, "edge" -&gt; false. This object would be placed into the context and read back for the reporting step.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">MutableSpan</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">An extremely common request is to adjust span data later, for example normalizing field names or values (such as http.route). For this reason, the span should be mutable, allowing the first handler to have side effects that result in consistency, and without the overhead of copying data.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">On the other hand, some outputs will want completely different data formats, intentionally inconsistent with what goes to Zipkin. For this to work, a "clone" method should be present on MutableSpan, to make a cheap copy which won't mutate the source. This can be used to route specific data downstream to other handlers while leaving the source unaffected for example to report to zipkin.</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">How to handle "skeletal traces"</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Skeletal traces, or ones that only include remote data are indeed a tough thing. The basic process is that you need to buffer all children until such time as the entrypoint is complete. Once you reach an "exit span" (ex client or producer spans), you can re-parent it to its first "entry span" (server or consumer). Doing this as a separate handler can allow longer term storage to have all remote spans even if the parenting isn't correct. Provided logs are not stained with parent IDs, they should also be in tact.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Note: this design is highly theoretical, so would need a learning test to prove it works.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">This seems a slightly different problem then the other use cases.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: agreed</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">I'm not sure how brave works, but at least in py\_zipkin you could write a firehose\_handler that drops all intermediate spans and fixes the parent\_span\_id for the outgoing span. Only question is: you've already sent the wrong parent\_span\_id to your downstream, how do you handle the incosistency in zipkin-server? Will the client's or the server's parent\_id win?</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: This is a good point, so there are a couple approaches to not writing the "incorrect parent ID" downstream. One is to not write a parent ID at all. This has the downside of a possible missing parent in case the client span is lost. It would be better to do that vs write different IDs. Regardless, grouping by entry span is something common in APMs and skeletal trace sortof proves that would work. OTOH, we don't have to implement all possible uses of this.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  DR: </span><span class="author-a-z89zvdz70zz68zz71zqz77zrgz122z3bez66zz88z">Another option would be to allow spans to opt-out of firehose tracing by adding an extra argument to the constructor. If \`skip\_firehose\` is set, you don't generate the span object at all. This would prevent you from doing both metrics and skeletal traces at the same time, but since this document is only talking about adding 1 extra sink, you can't do that anyway.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  AC: This follows from my "original sin" of not describing the existing feature in Brave, which is that implementations can place extra state. But maybe it isn't. We usually don't change the api surface area for features that are not fully fleshed out. For example, extra field (baggage) propagation is an extension, not a primary field in the trace context. Internally, it uses this thing called "extra". Back to the firehose thing.. becuase they use the same data, it wouldn't make sense for localSampled false to override sampled = true. We still need the data to satisfy normal existing tracing. So the only case we look at this is when sampled is not true. If there was a "firehose" implementation, for example, metrics, its job is to set that flag. Otherwise it would default to false, and not record anything. In other words, back to the combination of OR decisions above, we only record data when there is at least one consumer of it.</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">  A secondary source, though, should not be able to make the primary sampling of true impossible. Even if we wanted that, that seems a completely different thing, such as Tracing.noop which is a "break glass" mechanism to ignore sampling, or a propagation decorator to switch sampling back to false. Through extensions, we wouldn't want to break semantics of the primary sampling mechanism defined in B3, for example, see "true" but not send data, as this would break hierarchy </span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Prior art and design inputs</span>
--------------------------------------------------------------------------------------------

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Tracing libraries have had decorators or features for collection of data for a fair amount of time. In fact, most APMs always collect data locally, especially to enable aggregations. Here are some key things that influence the design</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Readback of data</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The most major implication of firehose is the ability to read-back data. For example, you need to read the name or tag to decide whether or not to keep the data or ignore it. For this to work, it needs to be collected and stored in an intermediate model even when not sampled for remote stuff</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0"> \* census has a readback api called SpanData ( it is a accessor that mirrors the setters on Span)</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0"> \* opentracing has a contributed extension also named SpanData (an immutable data structure)</span>

### Chicken/egg problem of recording data

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">A chicken/egg problem of readback is.. how do you know to record it in the first place? For example, the decision to sample or not can sometimes be a function of input data. For example, in Brave there is an HttpSampler which can say if a span should be sampled based on the http request line. How do you get that data to a consumer like metrics?</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">In some cases, a preliminary builder object collects values which can then enter a sampling decision. OpenTracing has no sampling api, so it is implementation-specific how to decide whether or not to collect data, regardless of if it is sent remotely.</span>

#### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Sidebar on "stateless" aggregation: is it really stateless?</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">OpenTracing's java-api-extensions library suggests two observer models: stateful and stateless. Incidentally, both imply accumulation of state, as SpanData present in both models has readback apis! You'll notice this looking carefully at SpanObserver and TracerObserver. For example, while MetricsObserver in the java-metrics project indeed doesn't collect intermediate state (even if maybe it should as route is usually added late), initial data was collected as SpanData. The default implementation of SpanData (APIExtensionsSpan) caches all data.</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">The summary is that at least in OpenTracing's default contrib library, reporting to other sources implies recording data always. This occurs even when edge cases are not expressly addressed (such as late data about http routes).</span>

#### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">OpenCensus and its two local flags: sampleToLocalSpanStore and recordEvents</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">OpenCensus has interestingly two flags which are often set true in tandem: sampleToLocalSpanStore and recordEvents</span>
<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Primarily, this supports local "agent like functionality" such as zPages and latency based heuristics. However, the relationship between the two properties is not entirely clear, and usually these are hard-coded or code-generated to true</span>

### <span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Ingress/Egress only span metrics</span>

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Particularly metrics can be derived from spans about inbound and outbound traffic. For example, both opencensus and opentracing record data by default on RPC spans. It matters less why the data is consumed, but OpenCensus setRecordEvents(true) does so for its zPages functionality and the OpenTracing java-metrics extension does so for metrics.</span>

### Dependency graph generation

<span class="author-a-z70zz82zyz88zrz82za4m2vz87z8z79zf0">Skywalking and other APM systems use propagation values to stream service dependency information. Provided the services are identified consistently, this does not require any request-scoped data except the inbound service name. However, this can only provide links, not complete paths of a service call. For example, to tell that an outbound request related to an inbound request, you'll need to retain parent-child relationships. This implies that a full subgraph needs to be analyzed, including parent/child identifiers. To get a full subgraph, recording state must be inherited from parent to child.</span>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
