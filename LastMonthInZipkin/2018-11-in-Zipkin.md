We've had a lot of work in the last month. As a reminder, what's mentioned here are highlights, not a comprehensive release notes. For more details refer to the repositories or ask on [gitter](https://gitter.im/openzipkin/zipkin).

Notably, we are working towards a [[new UI|2018-12-03-Founding-the-new-UI]], called "Lens" contributed by LINE. Among other things, this will support [site-specific tags](https://github.com/openzipkin/zipkin/issues/2236), which is a way for folks to customize search and presentation with auto-completed tags (such as environment name). We are considering a number of new features, please [search for UI enhancements](https://github.com/openzipkin/zipkin/issues?utf8=%E2%9C%93&amp;q=is%3Aissue+is%3Aopen+label%3Aui+label%3Aenhancement) and comment on things you like.

There's also a significant amount of work on Kafka Streams. This includes better [fidelity on the java side](https://github.com/openzipkin/brave/pull/833) even though there are still no instrumentation hooks to hide trace handling. Also, there is an experimental replacement for the service dependencies spark job written in [Kafka Streams](https://github.com/sysco-middleware/zipkin-dependencies-streaming).

You may have noticed our [[site documents|Sites]] grew significantly, even some sites mentioning which tags they use on a daily basis. We also added [example traces](https://github.com/openzipkin/zipkin/tree/master/zipkin-lens/testdata) for use in testing the UI and also asking routine questions people have about trace data.

We are likely to attic [zipkin-azure](https://github.com/openzipkin/zipkin-azure) as no one has completed transports, nor updated it for library skew in upstream microsoft libraries. This is an alternative to moving it to Apache as we don't want to move unhealthy code there.

On the Apache side, we have a new mentor, [Sheng Wu](https://github.com/wu-sheng), who will help us as we transition towards ASF releases. We have quite a lot of progress made on IP clearance and expect to migrate repositories when that's complete, possibly in December.

Here's a quick round of notable updates, broken down by repo.

 * [brave](https://github.com/openzipkin/brave) (our java library) is working on a rate-limited sampler to help control trace volume. It will be out in the next release.
 * [py_zipkin](https://github.com/Yelp/py_zipkin/pulse/monthly) added a library to support conversions between v1 and v2 formats.
 * [zipkin](https://github.com/openzipkin/zipkin) 2.11.11 is out with JRE 11 support and a lot of UI refactoring in preparation for "project lens".
 * [zipkin-aws](https://github.com/openzipkin/zipkin-aws) will soon have SDK v2 support
 * [zipkin-gcp](https://github.com/openzipkin/zipkin-gcp) has better support for google trace headers
 * [zipkin-go](https://github.com/openzipkin/zipkin-go) added go modules support, protobuf encoding and gRPC instrumentation.
 * [zipkin-js](https://github.com/openzipkin/zipkin-js) added superagent and gRPC instrumentation, dropped node.js 4, and looks forward towards a 1.0 release in Typescript.
