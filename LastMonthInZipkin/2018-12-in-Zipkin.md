Closing out 2018 was quite a lot of fun, with hurrahs about our [main repo](https://github.com/openzipkin/zipkin) going well over 10k stars, and a lot of fresh work. We'll go over highlights below, but refer to the repositories or ask on [gitter](https://gitter.im/openzipkin/zipkin") for more details.

Last month, we introduced the new UI: [Zipkin Lens](https://github.com/openzipkin/zipkin/tree/master/zipkin-lens). You can toy with it while it evolves by using the [zipkin-ui](https://github.com/openzipkin/docker-zipkin#ui) image. There's a lot of work going on with regards to layout, notably a customizable search bar like below:

<img src="https://user-images.githubusercontent.com/19551419/50552881-284f3d00-0ce0-11e9-9e2a-989be727f5cb.png" width="1024" height="225" />

Lens will soon support auto-completion of site-specific tags such as application environment name. This is pending some storage and api work which will land in January.

Another exciting development has been around a [protobuf service endpoint](https://github.com/openzipkin/zipkin-api/issues/57). Currently, applications can send zipkin data in proto3 format. However some are excited to use gRPC instead of raw http. Towards that end, we'll expose a unary gRPC service, for parity with other transports and in support of limited clients such as [gRPC-Web](https://github.com/grpc/grpc-web) (javascript). We may do a streaming service later depending on how experiments go. To keep configuration easy, we plan to use [Armeria](https://github.com/line/armeria) instead of exposing a second http port for gRPC.

Here's a quick round of notable updates, broken down by repo.

 * [brave](https://github.com/openzipkin/brave) (our java library) added a [rate-limited sampler](https://github.com/openzipkin/brave/blob/master/brave/src/main/java/brave/sampler/RateLimitingSampler.java), [a local root ID](https://github.com/openzipkin/brave/blob/master/brave/src/main/java/brave/propagation/TraceContext.java#L103) for partitioning data, and [Java Flight Recorder](https://github.com/openzipkin/brave/blob/master/context/jfr) trace ID integration.
 * [zipkin](https://github.com/openzipkin/zipkin) fixed a translation bug for chinese users. Work is in progress for autocompletion and universal search bar.
 * [zipkin-api](https://github.com/openzipkin/zipkin-api) is considering a design for a protobuf service (gRPC) endpoint.
 * [zipkin-aws](https://github.com/openzipkin/zipkin-aws) released [SDK v2 support](https://github.com/openzipkin/zipkin-aws/tree/master/brave-instrumentation/aws-java-sdk-v2-core)
 * [zipkin-azure](https://github.com/openzipkin-attic/zipkin-azure) is now in the attic and no longer released.
 * [zipkin-gcp](https://github.com/openzipkin/zipkin-gcp) will soon send data to the [Stackdriver v2 endpoint](https://cloud.google.com/trace/docs/reference/v2/rpc/google.devtools.cloudtrace.v2) instead of the v1 endpoint.
 * [zipkin-go](https://github.com/openzipkin/zipkin-go) added gRPC server instrumentation and log customization for http errors
 * [zipkin-js](https://github.com/openzipkin/zipkin-js) improved express middleware and the build process. Browser-based tracing is clarified and progressing through an example [angular repository](https://github.com/ewhauser/angular-tracing)
 * [brave-ratpack](https://github.com/openzipkin-contrib/brave-ratpack) published its [first release](https://search.maven.org/search?q=a:brave-ratpack) after migration from https://github.com/hyleung/ratpack-zipkin