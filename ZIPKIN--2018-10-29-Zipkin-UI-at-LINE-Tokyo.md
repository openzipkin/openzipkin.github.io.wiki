1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Workshops](Workshops_93323491.html)</span>

<span id="title-text"> ZIPKIN : 2018-10-29 Zipkin UI at LINE Tokyo </span>
==========================================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Nov 08, 2018

<span style="color: rgb(0,0,0);">Goal</span>
--------------------------------------------

LINE has 1.5 engineers on Zipkin and through experience have created their own UI internally

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/95652429/95652439.png" class="confluence-embedded-image" height="250" /></span>

Our goal is to understand how this work can be open sourced, or merged with our existing UI in a way that leverages LINE's work and keeps it maintained.

### <span style="color: rgb(102,102,102);">Date</span>

<span style="color: rgb(0,0,0);"><span style="color: rgb(0,0,0);">29 </span>Oct - 1 Nov 2018 during working hours</span><span style="color: rgb(0,0,0);"> in JST (UTC +9)</span>

### <span style="color: rgb(102,102,102);">Location</span>

<span style="color: rgb(0,0,0);">LINE HQ JR Shinjuku Miraina Tower, 23rd Floor</span>

<span style="color: rgb(0,0,0);"><span style="color: rgb(20,23,26);">F</span></span><span style="color: rgb(0,0,0);">olks attending will need to coordinate offline</span>

### <span style="color: rgb(102,102,102);">Output</span>

<span style="color: rgb(0,0,0);">We will add notes at the bottom of this document including links to things discussed and any takeaways.</span>

Attendees
---------

<span style="color: rgb(0,0,0);">The scope of this workshop assumes attendees are intimately familiar with Zipkin, as we have to discuss details of UI design.</span>

<span style="color: rgb(0,0,0);">Being physically present is welcome, but on location constrained. Remote folks can join via</span><span style="color: rgb(0,0,0);"> </span><a href="https://gitter.im/openzipkin/zipkin" class="external-link"><span style="color: rgb(17,85,204);">Gitter</span></a><span style="color: rgb(0,0,0);"> and attend a TBD video call<a href="https://meet.google.com/bie-somo-rsm?authuser=1" class="external-link">.</a></span>

### <span style="color: rgb(102,102,102);">Attending on-site</span>

1.  <span style="letter-spacing: 0.0px;">Huy, LINE</span>

2.  <span style="letter-spacing: 0.0px;">Igarashi, LINE</span>

3.  <span style="letter-spacing: 0.0px;">Adrian, Pivotal</span>

<span style="color: rgb(0,0,0);">Homework</span>
------------------------------------------------

<span style="color: rgb(0,0,0);">Please review the following before the meeting</span>

<a href="https://developers.soundcloud.com/blog/using-kubernetes-pod-metadata-to-improve-zipkin-traces" class="external-link">P</a><a href="https://speakerdeck.com/adriancole/messaging-the-second-hardest-thing-to-trace" class="external-link">resentation that shows current UI both RPC and Messaging patterns</a>

<a href="https://github.com/openzipkin/zipkin/tree/master/zipkin-ui" class="external-link">UI source code</a>

<a href="https://github.com/openzipkin/docker-zipkin/tree/master/zipkin-ui" class="external-link">How to optionally mount the UI on nginx</a>

Major issues:

<a href="https://github.com/openzipkin/zipkin/issues/1577" class="external-link">UI renovation</a>

Alternative Zipkin UIs:

<a href="https://github.com/msindwan/zipkin-view" class="external-link">React UI</a> - <span class="inline-comment-marker" data-ref="038ef057-dcc1-438d-8a0c-89c31466de42">active, but single person and incomplete</span>

<a href="https://github.com/openzipkin-attic/zipkin-ui" class="external-link">Angular UI</a> - cautionary tale as it was abandoned

UIs made for others, but work against Zipkin Api:

<a href="https://github.com/ExpediaDotCom/haystack-ui" class="external-link">Haystack UI</a> - some functionality works against a stock zipkin server

<span style="color: rgb(0,0,0);">Agenda</span>
----------------------------------------------

<span style="color: rgb(102,102,102);">If any segment is </span><span style="color: rgb(0,0,0);">highlighted in blue, it will</span><span style="color: rgb(0,0,0);"> be firmly coordinated for remote folks. Other segments may be lax or completely open ended.</span>

### <span style="color: rgb(102,102,102);">Monday, Oct 29</span>

|        |                                                    |
|--------|----------------------------------------------------|
| 2:00pm | introductions                                      |
| 2:30pm | Overview zipkin's current UI                       |
| 4:00pm | <span>O</span>verview's internal UI and motivation |
| 5:30pm | Overview of dependency work                        |

### <span style="color: rgb(102,102,102);">Tuesday, Oct 30</span>

|        |                                                                                                        |
|--------|--------------------------------------------------------------------------------------------------------|
| 1:00pm | Vinay on haystack-ui <a href="https://bluejeans.com/mchandramouli" class="external-link">bluejeans</a> |
| 3:00pm | Discussion on shared spans and impact to UI                                                            |

### <span style="color: rgb(102,102,102);">Wednesday, Oct 31</span>

|         |                            |
|---------|----------------------------|
| 12:00pm | LINE Team lunch and social |
| 2:30pm  | UI hacking                 |

### <span style="color: rgb(102,102,102);">Thursday, Nov 1</span>

|         |                                                                                                                                   |
|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 10:00am | UI hacking                                                                                                                        |
| 5:30pm  | round up                                                                                                                          |
| 6:00pm  | Beers at <a href="https://www.ratebeer.com/p/the-griffon-at-shinjuku-tokyo/34059/" class="external-link">The Griffon Shinjuku</a> |

<span style="color: rgb(0,0,0);">Outcomes</span>
------------------------------------------------

### <span style="color: rgb(0,0,0);">Planning</span>

<span style="color: rgb(0,0,0);">Came away with a plan to improve the UI and integrate LINE functionality:</span>

-   <span style="color: rgb(0,0,0);">Adrian will <a href="https://github.com/openzipkin/zipkin/issues/2217" class="external-link">refactor the existing UI to v2 model</a></span><span style="color: rgb(0,0,0);"> so that migration is easy, reviewing with Igarashi and Raja for knowledge transfer</span>
-   <span style="color: rgb(0,0,0);">Huy will start the process to open source internal work, this is paperwork related.</span>
-   <span style="color: rgb(0,0,0);">Igarashi will lead design of a revamp or replacement of the Zipkin dependencies screen</span>
-   <span style="color: rgb(0,0,0);">We will integrate the two UIs once both are at v2 model and use normal github issues for new features like auto-complete site-specific tags.</span>

<span style="color: rgb(0,0,0);">We agree some important features will be led by LINE once the basic UI replacement is OSS:
</span>

-   <span style="color: rgb(0,0,0);">contextual search like Haystack UI and AWS X-Ray (ex completion and hold constant across screens like trace search and dependencies)</span>
-   <span style="color: rgb(0,0,0);">site-specific auto-complete tags (this implies indexing api, but that is not too bad)
    </span>

### <span style="color: rgb(0,0,0);">Social</span>

<span style="color: rgb(0,0,0);">Good connection between Huy, Igarashi and Adrian for following up UI work
</span>

<span style="color: rgb(0,0,0);">Met the Expedia Haystack UI team and learned how it works and their motivations</span>

<span style="color: rgb(0,0,0);">Learned about Zipkin usage from users at LINE
</span>

### <span style="color: rgb(0,0,0);">Code improvements</span>

<span style="color: rgb(0,0,0);"><a href="https://github.com/ExpediaDotCom/haystack-ui/pull/420" class="external-link">Added Zipkin service graph integration to Haystack UI</a>
</span>

<span style="color: rgb(0,0,0);"><a href="https://github.com/openzipkin/zipkin/pull/2229" class="external-link">Backfilled UI tests around clock skew</a> so we don't break in v2 conversion
</span>

<span style="color: rgb(0,0,0);"><a href="https://github.com/openzipkin/zipkin/pull/2232" class="external-link">Fixed the visualization of relative span duration on index page</a></span>

### <span style="color: rgb(0,0,0);">Documentation improvements</span>

<span style="color: rgb(0,0,0);"><a href="https://github.com/openzipkin/docker-zipkin/pull/191" class="external-link"><span style="color: rgb(0,0,0);">zipkin-ui proxy explained</span></a>
</span>

<span style="color: rgb(0,0,0);">
</span>
---------------------------------

<span style="color: rgb(0,0,0);">Notes</span>
---------------------------------------------

### <span style="color: rgb(0,0,0);">10-29</span>

<span style="color: rgb(0,0,0);">Monday, we met and overviewed the various connection points about the zipkin data model and UI. Most importantly, the "service" concept. For example, at LINE they had users who would put "junk" into the service name field. Their new UI would dodge this problem by using a similarly purposed "InstanceID" tag (which was indexed separately in elasticsearch). Over a while of discussion, I believe we (Huy, Igarashi and Adrian) came to the conclusion that sites should use the most appropriate value for "service", especially one that has clear guidance. As such, if "InstanceID" is a site-specific service identifier, it may be the best value to use for zipkin service as this causes less work and confusion.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">We also discussed the knock-on effects of bad services names, namely that the service graph can become useless as well any future tooling that builds on aggregations. LINE were already aware of some of the efforts to mitigate bad services names, such as the <a href="https://developers.soundcloud.com/blog/using-kubernetes-pod-metadata-to-improve-zipkin-traces" class="external-link">blog by soundcloud</a>. </span>

LINE desires a service graph functionality, but does not necessarily buy into a view that shows the entire architecture. We discussed visualization problems and that maybe 15-25 elements of interest might be max a user can understand at a time. They've thought about a profile aspect to the UI where you can tell which services the user owns and so only show perhaps 1 service up and 3 down from that. To extend the network could be implicit, for example, favoriting traces could hint at services of interest.

We also discussed the trace view can be large and hard to tell if is the same as another trace due to cardinality concerns such as the count of redis calls. Extending the trace view to include a trace-specific aggregation could help compare traces visually as their service aggregates should appear the same.

Another feature discussed is more indexing flexibility. For example, a configuration to choose which tags can be built-in search controls, possibly affecting indexing directly or reflective of custom templates. The key here is to declare a mapping such as "Instance Id" to "instance.id" and a way to populate the values for auto-completion which is similar in nature to how service/span names work.

### <span style="color: rgb(0,0,0);">10-30</span>

#### <span style="color: rgb(0,0,0);">haystack UI</span>

<span style="color: rgb(0,0,0);">Attendees:</span>

<span style="color: rgb(0,0,0);">Magesh (Haystack Lead) and Vinay (UI/UX lead) Abhishek (UI eng) Jason (UI eng)</span>

<span style="color: rgb(0,0,0);">Adrian Huy Igarashi</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Authentication isn't in the OSS Haystack UI by default, but it is integrated internal to Haystack (Passport). OSS can be anything like SAML or Passport.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">App revolves around the search bar, which are effectively tags.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">The service graph is based on netflix vizceral. The colors of the nodes reflect the state. data is fed independent from trace stuff.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">UI has config/base.js and "connectors" are reflective of modules such as serviceGraph. They can be deployed individually. </span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Haystack has ES (search attributes, tags) Cassandra (spans) Kafka (backbone). Because we have ES, we can use the same for things like configuration (convenience).</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">If deploying the whole haystack via terraform, where you decide what is there or not, right now the UI config is decoupled, but there could be a future where the config is materialized at the same time.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Inside a connector, there are feature switches used until it matures. </span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Context of universal search is the "service" for example this can help you look across Traces, Trends, Alerts and Service Graph. Tags are whitelisted for search. you can predefine which tags are available for search.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">In trace research, we are thinking about a "spans view" This flattens out the spans into events which can be easier for filtering spans.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">The trace also has a service aggregation for (average) </span><span style="color: rgb(0,0,0);">latency purposes. It is also color coded for quick understanding if something crosses datacenters. There is another view which puts the system aggregate numbers instead. It was originally plotted side by side but it didn't work in practice due to busy'ness.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">A third stage is to show the service performance for each service in the trace (Trends). This is used much more for operations folks.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Haystack UI is intending to allow you to transition from a pure tracing into an APM</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Related traces could be an option for finding like ones from the same user</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Trends: only interested in count, duration and success ratio. you can easily transition into a trace search from this. For example, this can reduce the time spent finding anomalies such as a price scraping bot. The trends are about the downstream calls except the first row which is the incoming requests.. the other rows are for each operation called (any calls, not just remote ones).</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">data only comes from three places haystack, graphite, or business metrics: anomaly detection comes runs over all of this.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">service graph is one level up and one level down.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">for customer support (one tier up that are tech savvy) all requests and response payloads are captured with a linked tag to a blob service. this is the most frequently used feature in troubleshooting.</span>

<span style="color: rgb(0,0,0);">customer service index is retained longer and only a few calls. and the names are sanitized to be easier to understand</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Q: how did all of this happen?</span>

<span style="color: rgb(0,0,0);">A: traditionally (2011), we had 4 systems: splunk, graphite (now gorrilla/metrictank), telemetry (graphite). Now, core data still exists in individual sources (like metric tank), and haystack presents the same data. We got comments trends and alerts view, the operations team love having everything in one place. Our intent is to reduce the time people spend in different splunk indexes.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Q4 wil include service graph snapshots every few minutes to help understand graph anomalies.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Q: how does whitelisting work? terraform has an initial list of tags and you can also update at runtime (k8s job) to change the whitelist (and also index accordingly)</span>

<span style="color: rgb(0,0,0);">(Magesh) In Q1 there will a control plane functionality.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Q: how often are whitelist changes?</span>

<span style="color: rgb(0,0,0);">(Magesh) Used to be frequent, but less now. These are targeted towards core attributes, like well known site IDs. Some teams ask for different fields such as PNR for flights. One large deployment for multiple brands (expedia orbitz travelocity etc) and then another separate one for homeaway.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Haystack is used also in support use cases, such as duplicate charges. To see if something happened or not for customer support. There is some temporary indexing.</span>

<span style="color: rgb(0,0,0);">Q: what about the provenance use case? A: that's one reason we have a separate index for customer service, but we are still figuring out how to deal with the delineation between authoritative transaction info vs trace info.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Q: how do you deal with bad quality service names</span>

<span style="color: rgb(0,0,0);">A: there's automation that is required before launching a service. everything must match service name to DNS everything. This doesn't solve the business name though.. as they can identify the downstream as something not authoritative.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Discussed a user based context in the past, but currently going with contextualized views. wouldn't be hard one simple way is to track history of searches.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">30TB in protobuf is 4 days of spans in cassandra. s3 is json format (28 days) 300-400K spans/second</span>

<span style="color: rgb(0,0,0);">one system is sampled 3.6B spans/day so sampled down 1%</span>

<span style="color: rgb(0,0,0);">largest costs are from storage nodes (cassandra) 1/3rd the cost. experimenting with hosted aurora to reduce that cost. also interested in query </span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Expedia: tenancy is something to help with in the future, for example only expedia, only travelocity etc (branding). in that case the root span could tag and clarify the primary brand of a trace.</span>

<span style="color: rgb(0,0,0);">Line: we have an "unrelated services" problem and being able to only see data tagged with a specific project can help filter out noise.</span>

<span style="color: rgb(0,0,0);">
</span>

#### <span style="color: rgb(0,0,0);">How to proceed the zipkin UI</span>

<span style="color: rgb(0,0,0);">To converge internal work with external, it seems first step is to make both v2 internal. There's a lot of hard code only there to satisfy v1 (like constant conventions etc).  We can also introduce a stub api endpoint to defer some harder code like clock skew correction.</span>

1.  <span style="color: rgb(0,0,0);">raise small pull requests to make the normal UI v2 internally</span>
2.  <span style="color: rgb(0,0,0);">add the ability to use a mock api, with 5 example traces like RPC messaging etc.</span>
3.  <span style="color: rgb(0,0,0);">As soon as both versions use V2, start integration discussions.</span>

#### <span style="color: rgb(0,0,0);">Feedback on UI</span>

<span style="color: rgb(0,0,0);">Want search form to be site-specific. For example, whitelisted tags that can have auto-complete data pre-populated. This can include fields like user countries.</span>

Want a different UI control for date calculation such as grafana's expression now-6hr or date

<span style="color: rgb(0,0,0);"> (should watch that this control can't offer an unsolvable query like data before TTL)</span>

<span style="color: rgb(0,0,0);">
</span>

### <span style="color: rgb(0,0,0);">10-31</span>

<span style="color: rgb(0,0,0);">Several members of LINE met for lunch and had a chat. All of them have used Zipkin, Stewart at his previous company. Xu JunJian asked about how beginners can understand the difference between trace propagation and trace lifecycle. Adrian tried to walk through this, noting propagation is similar in difficultly making something like a user ID flow through a system, and be accessible to arbitrary code. Stewart noted that in scala, this is typically addressed through implicits. Since the question was about brave, we highlighted that ScopedSpan is simpler but only works for synchronous activity. Normal span allows you to split so that async interceptors can be invoked under the right context. However, it is all admittedly not really a beginner topic, except that to begin async tracing this must be understood.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">After lunch, Xu JunJian came and chatted a while in follow-up with Adrian. He noted that particularly Kotlin may become a problem for asynchronous trace context propagation due to the way coroutines work. This is not something we handle at the moment, so opened <a href="https://github.com/openzipkin/brave/issues/820" class="external-link">this</a>. Also discussed was how to do sampling, notably how an "important user" such as one with 500 followers can get more traces than others. This is a form of "parameterized sampling" which is possible by inspecting the request. We overviewed existing tech such as the <a href="https://github.com/openzipkin/brave/tree/master/instrumentation/http#sampling-policy" class="external-link">HttpSampler</a>, noting that Armeria might not support the HttpSampler yet.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">Following that, Igarashi-san and Adrian debugged whether or not it was necessary to do clock skew adjustment for the index page. This was more difficult than expected due to lack of test coverage, so we <a href="https://github.com/openzipkin/zipkin/pull/2229" class="external-link">fixed that</a> before saying for sure "yes". However, we are not confident in the algorithm used for the service percentages. This will have to be revisited.</span>

### <span style="color: rgb(0,0,0);">11-1</span>

#### Options for service graph revamp

Igarashi, Adrian, Huy and Raja brainstormed a bit on some options for refreshing the dependency graph. Thinking includes replacing the current code with a newer version of dagre-d3, using a different d3 library like <a href="https://github.com/plotly/react-cytoscapejs" class="external-link">cytoscape</a>, or something different like <a href="https://github.com/Netflix/vizceral" class="external-link">vizceral</a>. We decided to play with Vizceral via a Haystack integration experiment.

#### Experiment with Haystack for service graph

Igarashi and Adrian spent time integrating zipkin with the haystack UI <a href="https://github.com/ExpediaDotCom/haystack-ui/pull/420" class="uri" class="external-link">https://github.com/ExpediaDotCom/haystack-ui/pull/420</a>

We found something that may not be obvious, which is that haystack UI includes a separate proxy server which mediates between apis like our dependency graph, and the UI code's api. Incidentally, zipkin used to have this approach (zipkin-web), but we switched to pure javascript in the client. The split between code in the browser vs code in the server made some things a little hard to debug. At any rate it is interesting to know there is a proxy element.

Through this proof of concept we learned that the haystack graph splits each connected network onto a new pane. It also has some animations related to "requests per second". 

Consider the following zipkin test data: including messaging data from Ascend and RPC data from netflix

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/95652429/95653808.png" class="confluence-embedded-image" height="250" /></span>

Haystack would split these into two tabs like this:

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/95652429/95653809.png" class="confluence-embedded-image" height="250" /></span><span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/95652429/95653810.png" class="confluence-embedded-image" height="250" /></span>

This seems to be useful when you have one zipkin environment used for many applications which operate in silos. However, Huy noticed that many zipkin sites may not have cleanly named services, so graphs may be so numerous that a tab approach could be bad. In this case, a drop-down could be more effective (if splitting).

The other thing interesting is that the links are associated with a rate of requests per second, something like this:

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/95652429/95653811.png" class="confluence-embedded-image" height="250" /></span>

<span style="color: rgb(0,0,0);">The layout is clean and neat, though it is likely an average rate will be misleading, especially as Zipkin data is often sampled. In fact we used to have rate-like info on our links but we removed it as it was misleading. In Expedia, it can make sense as they emit 100% data. Even if some sites might have "firehose" data into the dependency graph aggregator, we are still a bit suspicious about the rate. OTOH, error ratio is something we already support.. The tension is mainly about daily buckets and how unlikely rates would be helpful in that context.</span>

<span style="color: rgb(0,0,0);">As expedia focus on operation → operation links, we can also not really get a feel for how that would play out in Zipkin where often sites have even worse cardinality problems in span names than they do in service names. For now, we just use a span name "unknown" to make it work.</span>

<span style="color: rgb(0,0,0);">An overall impression is that it does look clean and can feel more modern than our dependency graph. However, we also have heard someone at Netflix call Vizceral "conference only" code, and this is concerning. That said, it is maintained and seems like at least Expedia like it.</span>

<span style="color: rgb(0,0,0);">Closing thoughts at LINE are that we are grateful to be able to experiment and it is nice to be able to accomplish something in a day, and that be likely to work in haystack. This may let people experiment with a vizceral type approach while design is thought through on our side, what to build into the current UI, or whether to just refresh it. From a design POV, we will lean on Igarashi to comeup with a proposal.</span>

<span style="color: rgb(0,0,0);">
</span>

<span style="color: rgb(0,0,0);">notes will run below here as the day progresses. Please don't write anything that shouldn't be publicly visible!</span>

Attachments:
------------

<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [9915d6a73fd02168d342d1d3035ac67c.png](attachments/95652429/95652439.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [Screen Shot 2018-11-01 at 2.37.49 PM.png](attachments/95652429/95653808.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [Screen Shot 2018-11-01 at 2.00.44 PM.png](attachments/95652429/95653809.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [Screen Shot 2018-11-01 at 2.00.52 PM.png](attachments/95652429/95653810.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [Screen Shot 2018-11-01 at 2.41.40 PM.png](attachments/95652429/95653811.png) (image/png)

Comments:
---------

<table>
<colgroup>
<col width="100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><span id="comment-115528694"></span>
<p><a href="http://news.mobile-phone.pk/" class="uri" class="external-link">http://news.mobile-phone.pk/</a></p>
<div class="smallfont" align="left" style="color: #666666; width: 98%; margin-bottom: 10px;">
<img src="assets/images/icons/contenttypes/comment_16.png" width="16" height="16" /> Posted by hertavein at May 30, 2019 10:48
</div></td>
</tr>
</tbody>
</table>

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
