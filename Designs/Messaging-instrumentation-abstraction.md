## Background and Motivation

Especially noticed in the Brave project, there are similar sampling and data policy concerns that apply to messaging in the same was as they do http. Users do not want to individually configure N libraries with similar features, rather one object that each of the relevant libraries can use. This can reduce copy/paste and modeling errors as well. Notably, messaging tracing is complex due to aspects such as producer/consumer relationships. An abstraction can help centralize tooling and documentation in the same way that we do for [http](https://github.com/apache/incubator-zipkin-brave/tree/master/instrumentation/http) Perhaps more importantly, this allows for compatibility tests to occur, also like [http-tests](https://github.com/apache/incubator-zipkin-brave/tree/master/instrumentation/http-tests), letting instrumentation authors find bugs faster and easier.

## Status

| language | status | tools supported |
| -------- | ------ | --------------- |
| java     | [draft](https://github.com/apache/incubator-zipkin-brave/pull/904#pullrequestreview-235347022) | kafka |

## Commonly parsed data

The tag names used in spans or metrics will vary, but the data needed will vary less. For example, even if we use a standard name in zipkin for a message topic, such as "messaging.topic", when exporting to other systems such as Amazon, this tag will be renamed. For this reason, we should consider the same parsing style as used in http, which focuses on getting the data independently from how it is named.

The following example is from the HTTP abstraction in Java. When we come up with a messaging abstraction, we should change this code block

```java
  public <Req> void request(HttpAdapter<Req, ?> adapter, Req req, SpanCustomizer customizer) {
    customizer.name(spanName(adapter, req));
    String method = adapter.method(req);
    if (method != null) customizer.tag("http.method", method);
    String path = adapter.path(req);
    if (path != null) customizer.tag("http.path", path);
  }
```

The following are functions that parse data, noted for whether they are default data, must be supported, or should be supported.

| function | required | default? | description | supported implementations (required implies all must support) |
| -------- | -------- | -------- | ----------- | ------------------------------------------------------------- |
| channel  | true     | span.tags.message.channel | | kafka |

## Design Concerns

### Thread disconnect between message consumption and processing

There can be a lag between message consumption and processing. This implies a possible requirement to store the parent span context in the message even for local processing. Another option is an identity-based lookup table.

Here's the code that shows this problem

```java
MessageDispatch md = unconsumedMessages.dequeueNoWait();

// there’s often no stack relationship between message
// consumption and processing!

if (md != null) {
    dispatch(md);
    return true;
}
```

Here's the concern put visually.

<img width="472" alt="Screen Shot 2019-05-09 at 8 15 16 AM" src="https://user-images.githubusercontent.com/64215/59989492-f953cb80-9671-11e9-963d-ebe0337bbf55.png">
