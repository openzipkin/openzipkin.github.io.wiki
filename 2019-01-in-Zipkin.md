1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[LastMonthInZipkin](LastMonthInZipkin_97553078.html)</span>

<span id="title-text"> ZIPKIN : 2019-01 in Zipkin </span>
=========================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Feb 10, 2019

January was a very busy month in Zipkin, in terms of innovation and moving things forward. We had two face-to-face workshops: at [Expedia Delhi](https://cwiki.apache.org/confluence/display/ZIPKIN/2019-01-15+Expedia+Haystack+and+Adaptive+Alerting) and at [Bas' house in Amersfoort](https://cwiki.apache.org/confluence/display/ZIPKIN/2019-01-30+Zipkin+PPMC+Pow-wow). This led to several works in progress: anomaly detection integration via Haystack, infrastructure setup for formal Apache releases, and near-real time trace processing with VoltDB. Meanwhile, our developing UI, Zipkin Lens, had a facelift and significant improvements in terms of search UX. We'll touch more on these topics below. As always, if this stuff interests you, let us know on <a href="https://gitter.im/openzipkin/zipkin" class="external-link">gitter</a> or <a href="https://github.com/openzipkin/zipkin/stargazers" class="external-link">click star</a> if you haven't yet!

### On Apache Releases

Before we dig in, LastMonthInZipkin is a bulletin for projects in and outside our org, in and outside the Apache Software Foundation. Since 2015, we recognize our community is composed of volunteers from different ecosystems. To eliminate any confusion, there is not yet a formal Apache release of Zipkin, and this is not a bulletin exclusive to ASF managed source.

That said, we aim to move everything destined to ASF there by the end of the quarter. If you are impatient for a formal Apache release, please help us finish!

### On Expedia Haystack, Adaptive Alerting and Hotels.com Pitchfork

Expedia sponsored many Zipkindred as well ecosystem folks from Homeaway and Hotels.com to a [workshop at their office in Delhi](https://cwiki.apache.org/confluence/display/ZIPKIN/2019-01-15+Expedia+Haystack+and+Adaptive+Alerting). When Zipkin site owner/contributors were asked what they were most interested in seeing.. almost everyone said anomaly detection on trace data.

The first two days, we dove deep into <a href="https://github.com/ExpediaDotCom/haystack" class="external-link">Haystack</a>, with origins in circa 2014 Zipkin. We learned how <a href="https://github.com/ExpediaDotCom/adaptive-alerting" class="external-link">adaptive alerting</a> fits in today and how it will in the future. Homeaway and Hotels.com told us how <a href="https://github.com/HotelsDotCom/pitchfork" class="external-link">Pitchfork</a> let them leverage existing Zipkin tracers with the Haystack backend. A lot of topics related to Kafka. For example, much of Haystack code is KStreams applications. It was also helpful our star <a href="https://github.com/jeqo" class="external-link">Jorge</a> was around, as he could discuss how tracing works in Kafak streaming architectures.

Not everything discussed was technical in nature, we also brainstormed on OSS in general. Expedia and folks built an impressive tracing and analysis system, holding nothing back from open source. We discussed how to attack engagement on this, whether that is using or contributing. By the end of the first two days, we knew integrating Zipkin and Haystack would be a clear win to share valuable code and grow our mutual ecosystems.

The surprise was day three. We didn't plan to code, but we did. By the end of the day, a pilot ran leveraging all four products, Haystack, Zipkin, Adaptive Alerting and Pitchfork. It showcased the same instrumentation 100% sampling for metrics and anomaly detection, yet sampling normally for raw traces. This work will released by Expedia in the upcoming months, so watch for their updates (and <a href="https://github.com/ExpediaDotCom/haystack/stargazers" class="external-link">star them</a>!). For now, here's a peek:

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/103089710/103089814.jpg" class="confluence-embedded-image" height="250" /></span><span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/103089710/103089818.png" class="confluence-embedded-image" height="250" /></span>

### PPMC pow-wow at Bas' house

Our PPMC [planned to meet in the Ardennes](https://cwiki.apache.org/confluence/display/ZIPKIN/2019-01-30+Zipkin+PPMC+Pow-wow) to regroup, now that we are in the Apache Software Foundation. Weather struck and some were delayed even getting to Europe. We had to change venues as the winter weather made it dangerous to drive. <a href="https://github.com/basvanbeek" class="external-link">Bas</a> hosted the four of us who could attend. In his kitchen, we progressed Apache deployment setup like Jenkins and various infrastructure we need. Meanwhile, we learned Bas uses VoltDB for timing data at his day job.. timing humans running a marathon. The use case of late reported and mixed quality data is ironically similar between timing data of people and production requests! Towards that end, we spiked a VoltDB experiment for late sampling and near-real time analysis. Follow this thread <a href="https://github.com/adriancole/zipkin-voltdb" class="external-link">here</a> until it matures.

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/103089710/103089815.jpg" class="confluence-embedded-image" width="400" /></span><span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/103089710/103089816.gif" class="confluence-embedded-image" width="350" /></span>

### Zipkin Lens facelift

Back in Asia, <a href="https://github.com/tacigar" class="external-link">Igarashi</a> and <a href="https://github.com/zeagord" class="external-link">Raja</a> continued to progress our emerging UI, Zipkin Lens. Notably, we changed the UI color scheme to match what users expect, and also refreshed the search UX based on <a href="https://github.com/ExpediaDotCom/haystack-ui" class="external-link">haystack-ui</a>. Finally, Lens now supports site-customizable auto-complete tags, such as what you see below.

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="assets/images/103089710/103089821.gif" class="confluence-embedded-image" height="112" /></span>

### Roundup

Here's a quick round of notable updates, broken down by repo.

<a href="https://github.com/apache/incubator-zipkin-brave-karaf" class="external-link">brave-karaf</a> migrated to the ASF org

<a href="https://github.com/openzipkin/zipkin" class="external-link">zipkin</a> added autocomplete tags api, hardened RabbitMQ and Cassandra logic, lots of work on Lens.

<a href="https://github.com/openzipkin/zipkin-api" class="external-link">zipkin-api</a> clarifies trace ID is encoded in big-endian byte order

<a href="https://github.com/openzipkin/zipkin-gcp" class="external-link">zipkin-gcp</a> now sends data to the <a href="https://cwiki.apache.org/confluence/pages/createpage.action?spaceKey=ZIPKIN&amp;title=v2+service&amp;linkCreation=true&amp;fromPageId=99844505" class="createlink">Stackdriver v2 endpoint</a> instead of the v1 endpoint.

<a href="https://github.com/openzipkin/zipkin-go" class="external-link">zipkin-go</a> adds ability to use protobuf encoding for the HTTP and Kafka transports. Default remains JSON.

<a href="https://github.com/openzipkin/zipkin-aws" class="external-link">zipkin4net</a> is <a href="https://github.com/openzipkin/zipkin4net/issues/230" class="external-link">seeking a champion</a>

Attachments:
------------

<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [haystack.jpg](attachments/103089710/103089814.jpg) (image/jpeg)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [jenkins.jpg](attachments/103089710/103089815.jpg) (image/jpeg)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [volt.gif](attachments/103089710/103089816.gif) (image/gif)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [haystack-demo.png](attachments/103089710/103089819.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [haystack-demo.png](attachments/103089710/103089818.png) (image/png)
<img src="assets/images/icons/bullet_blue.gif" width="8" height="8" /> [auto.gif](attachments/103089710/103089821.gif) (image/gif)

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
