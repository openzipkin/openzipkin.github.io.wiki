Zipkin is somewhat feature conservative due to the amount of effort involved to push things out to a large community. The designs here attempt to capture the problem space of matters that are independent of programming language robustly. Some designs are not yet acted upon, and would be indicated as such.

  * [b3 single header format](https://github.com/openzipkin/b3-propagation/blob/master/RATIONALE.md)
  * [Collector surge and error handling](Collector-surge-and-error-handling)
  * [Favorite trace](Favorite-trace)
  * [Firehose mode](Firehose-mode)
  * [Messaging instrumentation abstraction](Messaging-instrumentation-abstraction)
  * [Site-specific Tags](Site-specific-Tags)
  * [Secondary Sampling](https://github.com/openzipkin-contrib/zipkin-secondary-sampling/blob/master/docs/design.md)
  * [Data store tracing](Data-store-tracing)