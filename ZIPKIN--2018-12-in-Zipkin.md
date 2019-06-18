1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[LastMonthInZipkin](LastMonthInZipkin_97553078.html)</span>

<span id="title-text"> ZIPKIN : 2018-12 in Zipkin </span>
=========================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Jan 03, 2019

Closing out 2018 was quite a lot of fun, with hurrahs about our <a href="https://github.com/openzipkin/zipkin" class="external-link">main repo</a> going well over 10k stars, and a lot of fresh work. We'll go over highlights below, but refer to the repositories or ask on <a href="https://gitter.im/openzipkin/zipkin" class="external-link">gitter</a> for more details.

Last month, we introduced the new UI: <a href="https://github.com/openzipkin/zipkin/tree/master/zipkin-lens" class="external-link">Zipkin Lens</a>. You can toy with it while it evolves by using the <a href="https://github.com/openzipkin/docker-zipkin#ui" class="external-link">zipkin-ui</a> image. There's a lot of work going on with regards to layout, notably a customizable search bar like below:

<span class="confluence-embedded-file-wrapper confluence-embedded-manual-size"><img src="https://user-images.githubusercontent.com/19551419/50552881-284f3d00-0ce0-11e9-9e2a-989be727f5cb.png" class="confluence-embedded-image shrinkToFit transparent confluence-external-resource" width="1024" height="225" /></span>

Lens will soon support auto-completion of site-specific tags such as application environment name. This is pending some storage and api work which will land in January.

Another exciting development has been around a <a href="https://github.com/openzipkin/zipkin-api/issues/57" class="external-link">protobuf service endpoint</a>. Currently, applications can send zipkin data in proto3 format. However some are excited to use gRPC instead of raw http. Towards that end, we'll expose a unary gRPC service, for parity with other transports and in support of limited clients such as <a href="https://github.com/grpc/grpc-web" class="external-link">gRPC-Web</a> (javascript). We may do a streaming service later depending on how experiments go. To keep configuration easy, we plan to use <a href="https://github.com/line/armeria" class="external-link">Armeria</a> instead of exposing a second http port for gRPC.

Here's a quick round of notable updates, broken down by repo.

<a href="https://github.com/openzipkin/brave" class="external-link">brave</a> (our java library) added a <a href="https://github.com/openzipkin/brave/blob/master/brave/src/main/java/brave/sampler/RateLimitingSampler.java" class="external-link">rate-limited sampler</a>, <a href="https://github.com/openzipkin/brave/blob/master/brave/src/main/java/brave/propagation/TraceContext.java#L103" class="external-link">a local root ID</a> for partitioning data, and <a href="https://github.com/openzipkin/brave/blob/master/context/jfr" class="external-link">Java Flight Recorder</a> trace ID integration.

<a href="https://github.com/openzipkin/zipkin" class="external-link">zipkin</a> fixed a translation bug for chinese users. Work is in progress for autocompletion and universal search bar.

<a href="https://github.com/openzipkin/zipkin-api" class="external-link">zipkin-api</a> is considering a design for a protobuf service (gRPC) endpoint.

<a href="https://github.com/openzipkin/zipkin-aws" class="external-link">zipkin-aws</a> released <a href="https://github.com/openzipkin/zipkin-aws/tree/master/brave-instrumentation/aws-java-sdk-v2-core" class="external-link">SDK v2 support</a>

<a href="https://github.com/openzipkin-attic/zipkin-azure" class="external-link">zipkin-azure</a> is now in the attic and no longer released.

<a href="https://github.com/openzipkin/zipkin-gcp" class="external-link">zipkin-gcp</a> will soon send data to the <a href="/confluence/pages/createpage.action?spaceKey=ZIPKIN&amp;title=v2+service&amp;linkCreation=true&amp;fromPageId=99844505" class="createlink">Stackdriver v2 endpoint</a> instead of the v1 endpoint.

<a href="https://github.com/openzipkin/zipkin-go" class="external-link">zipkin-go</a> added gRPC server instrumentation and log customization for http errors

<a href="https://github.com/openzipkin/zipkin-js" class="external-link">zipkin-js</a> improved express middleware and the build process. Browser-based tracing is clarified and progressing through an example <a href="https://github.com/ewhauser/angular-tracing" class="external-link">angular repository</a>.

<a href="https://github.com/openzipkin-contrib/brave-ratpack" class="external-link">brave-ratpack</a> published <a href="https://search.maven.org/search?q=a:brave-ratpack" class="external-link">first</a> release after migration to <a href="https://github.com/openzipkin-contrib" class="external-link">openzipkin-contrib</a> from <a href="https://github.com/hyleung/ratpack-zipkin" class="uri" class="external-link">https://github.com/hyleung/ratpack-zipkin</a> 

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
